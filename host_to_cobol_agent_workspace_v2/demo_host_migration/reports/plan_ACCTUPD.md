# Plan de migracion — Unidad ACCTUPD

## 1. Alcance
Migrar unicamente el programa `ACCTUPD.host` a COBOL estructurado. **No se migran ni modifican** `BALQRY.host` ni `BATCHSETTLE.host`; ambos permanecen intactos en `legacy_host/src/`.

## 2. Inventario afectado
- Programa: ACCTUPD (`legacy_host/src/ACCTUPD.host`).
- Contrato de datos: `legacy_host/layouts/ACCOUNT.rec` (compartido con BALQRY/BATCHSETTLE, layout fuente no se altera).
- Caller: BATCHSETTLE invoca a ACCTUPD (`CALL ACCTUPD USING ACCOUNT-RECORD`) — la interfaz (record, orden de campos) se preserva exactamente, aunque BATCHSETTLE no se migre.
- Casos de prueba: `legacy_host/testdata/transactions.json` (5 escenarios), todos aplicables a ACCTUPD.

## 3. Contratos must-preserve
- Orden y longitud fisica de ACCOUNT-RECORD (46 bytes) — ver `reports/data_contract_ACCTUPD.md`.
- Codigos de retorno: 0=OK, 4=INVALID TRANSACTION, 8=INSUFFICIENT FUNDS, 12=ACCOUNT CLOSED.
- Secuencia de validacion: estado de cuenta (cerrada) -> tipo de transaccion valido -> fondos suficientes en debito.
- En rechazo, ACCT-BALANCE no se modifica.

## 4. Can-improve (no cambia comportamiento)
- EVALUATE en vez de IF anidados para validacion.
- 88-levels para estados de cuenta y tipo de transaccion.
- Paragraphs pequenos con una responsabilidad (VALIDATE-REQUEST, APPLY-TRANSACTION, SET-OUTCOME-*, PUBLISH-OUTCOME).
- Renombrar RETURN-CODE/MESSAGE a APP-RETURN-CODE/APP-MESSAGE (palabra reservada), sin cambiar PIC ni posicion.
- Refactor de limpieza (post-revision): se elimino la duplicacion del MOVE a APP-RETURN-CODE/APP-MESSAGE (repetido 4 veces) centralizandolo en el paragraph `PUBLISH-OUTCOME`; los paragraphs de resultado se unificaron bajo el prefijo `SET-OUTCOME-*` (antes mezclaban `REJECT-*` y `SET-SUCCESS`). Working-storage `WS-VALIDATION-FLAG` renombrado a `WS-REQUEST-STATUS-FLAG` (mas descriptivo). Sin cambio de RC, mensajes ni secuencia de validacion; revalidado con `validate_cobol.py` (PASS) y retrazado manual de los 5 escenarios (sin discrepancias).

## 5. Unidad migrable
Unica unidad: `ACCTUPD` (programa autocontenido, sin I/O de archivo propio, LINKAGE con ACCOUNT-RECORD).

## 6. Orden de migracion
1. Contrato de datos (copybook ACCOUNT.cpy) — completado.
2. Logica de negocio de ACCTUPD (validacion + aplicacion de transaccion) — completado.
3. I/O: no aplica (ACCTUPD no abre archivos; recibe el record por LINKAGE).
4. Orquestacion/job: fuera de alcance (pertenece a BATCHSETTLE, no migrado).

## 7. Matriz Source -> Target -> Test
| Source | Target | Test | Status |
|---|---|---|---|
| ACCTUPD.host (`IF ACCT-STATUS = "C"` -> RC 12) | ACCTUPD.cbl `SET-OUTCOME-ACCOUNT-CLOSED` + `PUBLISH-OUTCOME` | `transactions.json::closed` (status C, rc esperado 12, balance sin cambio) | PASS |
| ACCTUPD.host (TXN-TYPE credito -> suma) | ACCTUPD.cbl `APPLY-TRANSACTION` / TXN-CREDIT / `SET-OUTCOME-SUCCESS` | `transactions.json::credit_ok` (10000+2500=12500, rc 0) | PASS |
| ACCTUPD.host (debito, fondos ok -> resta) | ACCTUPD.cbl `APPLY-TRANSACTION` / TXN-DEBIT / `SET-OUTCOME-SUCCESS` | `transactions.json::debit_ok` (10000-2500=7500, rc 0) | PASS |
| ACCTUPD.host (debito, fondos insuficientes -> RC 8, sin cambio) | ACCTUPD.cbl `SET-OUTCOME-INSUFFICIENT-FUNDS` | `transactions.json::insufficient` (1000<2500, balance 1000, rc 8) | PASS |
| ACCTUPD.host (TXN-TYPE invalido -> RC 4) | ACCTUPD.cbl `SET-OUTCOME-INVALID-TRANSACTION` | `transactions.json::invalid` (type X, balance sin cambio, rc 4) | PASS |
| layouts/ACCOUNT.rec | target_cobol/copybooks/ACCOUNT.cpy | Conteo de campos y longitud total (46 bytes) | PASS |

## 8. Riesgos y supuestos
- SUPUESTO/riesgo: `APP-MESSAGE` PIC X(12) trunca mensajes legacy mas largos ("INVALID TRANSACTION", "INSUFFICIENT FUNDS"). No se alargo el campo sin aprobacion; documentado para decision funcional.
- SUPUESTO: encoding/representacion de signo de ACCT-BALANCE no especificado en el layout; se uso DISPLAY por defecto (ver `data_contract_ACCTUPD.md`).
- INFERENCIA: BATCHSETTLE seguira invocando a ACCTUPD con el mismo layout; como no se migro BATCHSETTLE, la interoperabilidad real COBOL-a-COBOL no se valida en esta unidad.
- No hay compilador COBOL (`cobc`) disponible en este entorno — solo quality gate estatico y trazado manual.

## 9. Criterios de salida
- COBOL generado sin placeholders, con divisiones completas — cumplido.
- Quality gate estatico (`validate_cobol.py`) en PASS para ACCTUPD.cbl.
- 5/5 escenarios de `transactions.json` trazados manualmente sin discrepancias.
- BALQRY.host y BATCHSETTLE.host sin modificar — verificado.
