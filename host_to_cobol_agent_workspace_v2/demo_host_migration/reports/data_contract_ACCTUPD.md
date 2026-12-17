# Matriz de contrato de datos — ACCOUNT-RECORD (unidad ACCTUPD)

Origen: `demo_host_migration/legacy_host/layouts/ACCOUNT.rec` (46 bytes totales, EVIDENCIA).
Destino: `demo_host_migration/target_cobol/copybooks/ACCOUNT.cpy`.

| Source field | Posicion | Tipo source | Longitud | COBOL field | PIC | Regla | Evidencia | Estado |
|---|---|---|---|---|---|---|---|---|
| ACCT-ID | 1 | ALPHA | 10 | ACCT-ID | X(10) | Identificador de cuenta | layouts/ACCOUNT.rec | Preservado |
| ACCT-STATUS | 2 | ALPHA | 1 | ACCT-STATUS | X | 'A'=activa (88 ACCOUNT-ACTIVE), 'C'=cerrada (88 ACCOUNT-CLOSED) | ACCTUPD.host (`IF ACCT-STATUS = "C"`) | Preservado + 88-level (mejora legibilidad, no cambia dato) |
| ACCT-BALANCE | 3 | NUMERIC-SIGNED | 9(9)V99 = 11 bytes | ACCT-BALANCE | S9(9)V99 | Saldo con signo, 2 decimales | layouts/ACCOUNT.rec | Preservado |
| TXN-TYPE | 4 | ALPHA | 1 | TXN-TYPE | X | 'C'=credito (88 TXN-CREDIT), 'D'=debito (88 TXN-DEBIT), otro=invalido | ACCTUPD.host | Preservado + 88-level |
| TXN-AMOUNT | 5 | NUMERIC | 9(7)V99 = 9 bytes | TXN-AMOUNT | 9(7)V99 | Monto sin signo, 2 decimales | layouts/ACCOUNT.rec | Preservado |
| RETURN-CODE | 6 | NUMERIC | 99 = 2 bytes | APP-RETURN-CODE | 99 | Codigo de retorno (0/4/8/12) | layouts/ACCOUNT.rec + ACCTUPD.host | Preservado (renombrado a APP-RETURN-CODE: `RETURN-CODE` es palabra reservada/registro especial en varios compiladores COBOL; mismo PIC y posicion) |
| MESSAGE | 7 | ALPHA | 12 | APP-MESSAGE | X(12) | Mensaje de estado | layouts/ACCOUNT.rec | Preservado (renombrado por el mismo motivo). **RIESGO**: mensajes legacy como "INVALID TRANSACTION" (19) o "INSUFFICIENT FUNDS" (19) exceden los 12 bytes contractuales; no se alargo el campo (evita romper compatibilidad byte a byte); queda como SUPUESTO/riesgo a confirmar. |

Total: 10+1+11+1+9+2+12 = 46 bytes — coincide con la longitud declarada en el layout (EVIDENCIA de integridad del mapeo).

## Encoding / signo — declaracion explicita
El layout fuente **no indica** encoding (EBCDIC/ASCII) ni representacion fisica del signo (overpunch, separado, packed/COMP-3). Se usa `PIC S9(9)V99` con `USAGE DISPLAY` (default COBOL) por ser la interpretacion mas neutra y no se asume packing sin evidencia. **SUPUESTO**: si el HOST real usaba COMP-3 o zoned con signo separado, esto debe confirmarse y ajustarse explicitamente (cambio de contrato, requiere aprobacion).

## Nombres renombrados (no son cambio de tipo/longitud/orden)
`RETURN-CODE` -> `APP-RETURN-CODE`, `MESSAGE` -> `APP-MESSAGE`: unicamente para evitar colision con palabras reservadas de COBOL. Posicion, PIC y semantica identicos.
