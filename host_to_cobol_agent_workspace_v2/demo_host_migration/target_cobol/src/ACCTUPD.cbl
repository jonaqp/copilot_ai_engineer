      *================================================================
      * PROGRAM:  ACCTUPD
      * ORIGEN:   demo_host_migration/legacy_host/src/ACCTUPD.host
      * PROPOSITO: Aplicar una transaccion (credito/debito) sobre
      *            ACCOUNT-RECORD, preservando las reglas legacy:
      *            - Cuenta cerrada rechaza la transaccion (RC 12).
      *            - Tipo de transaccion invalido rechaza (RC 4).
      *            - Debito sin fondos suficientes rechaza (RC 8).
      *            - Caso exitoso actualiza saldo y RC 0 / "OK".
      * NOTA:      BALQRY y BATCHSETTLE no fueron modificados; solo
      *            comparten el copybook ACCOUNT como contrato comun.
      *================================================================
       IDENTIFICATION DIVISION.
       PROGRAM-ID. ACCTUPD.

       DATA DIVISION.
       WORKING-STORAGE SECTION.
       01  WS-REQUEST-STATUS-FLAG        PIC X VALUE 'N'.
           88  REQUEST-REJECTED          VALUE 'Y'.
      *    Almacenamiento temporal del resultado antes de escribirlo
      *    en el record de salida (evita repetir el MOVE a
      *    APP-RETURN-CODE/APP-MESSAGE en cada paragraph de resultado).
       01  WS-OUTCOME-CODE               PIC 99.
       01  WS-OUTCOME-MESSAGE            PIC X(12).

       LINKAGE SECTION.
       COPY ACCOUNT.

       PROCEDURE DIVISION USING ACCOUNT-RECORD.
       MAIN-PROCESS.
           PERFORM VALIDATE-REQUEST
           IF NOT REQUEST-REJECTED
               PERFORM APPLY-TRANSACTION
           END-IF
           PERFORM PUBLISH-OUTCOME
           GOBACK.

      *----------------------------------------------------------------
      * Rechaza la solicitud si la cuenta esta cerrada o el tipo de
      * transaccion no es credito ni debito. Deja el resultado listo
      * en WS-OUTCOME-CODE/WS-OUTCOME-MESSAGE.
      *----------------------------------------------------------------
       VALIDATE-REQUEST.
           SET REQUEST-REJECTED TO FALSE
           EVALUATE TRUE
               WHEN ACCOUNT-CLOSED
                   PERFORM SET-OUTCOME-ACCOUNT-CLOSED
               WHEN NOT TXN-CREDIT AND NOT TXN-DEBIT
                   PERFORM SET-OUTCOME-INVALID-TRANSACTION
               WHEN OTHER
                   CONTINUE
           END-EVALUATE.

      *----------------------------------------------------------------
      * Aplica la transaccion ya validada: credito suma, debito resta
      * si hay fondos suficientes; si no, rechaza con RC 8.
      *----------------------------------------------------------------
       APPLY-TRANSACTION.
           IF TXN-CREDIT
               ADD TXN-AMOUNT TO ACCT-BALANCE
               PERFORM SET-OUTCOME-SUCCESS
           ELSE
               IF ACCT-BALANCE < TXN-AMOUNT
                   PERFORM SET-OUTCOME-INSUFFICIENT-FUNDS
               ELSE
                   SUBTRACT TXN-AMOUNT FROM ACCT-BALANCE
                   PERFORM SET-OUTCOME-SUCCESS
               END-IF
           END-IF.

       SET-OUTCOME-ACCOUNT-CLOSED.
           MOVE 12 TO WS-OUTCOME-CODE
           MOVE 'ACCOUNT CLOSED' TO WS-OUTCOME-MESSAGE
           SET REQUEST-REJECTED TO TRUE.

       SET-OUTCOME-INVALID-TRANSACTION.
           MOVE 4 TO WS-OUTCOME-CODE
           MOVE 'INVALID TRANSACTION' TO WS-OUTCOME-MESSAGE
           SET REQUEST-REJECTED TO TRUE.

       SET-OUTCOME-INSUFFICIENT-FUNDS.
           MOVE 8 TO WS-OUTCOME-CODE
           MOVE 'INSUFFICIENT FUNDS' TO WS-OUTCOME-MESSAGE.

       SET-OUTCOME-SUCCESS.
           MOVE 0 TO WS-OUTCOME-CODE
           MOVE 'OK' TO WS-OUTCOME-MESSAGE.

      *----------------------------------------------------------------
      * Unico punto donde el resultado se escribe en el record de
      * salida (LINKAGE). Antes este MOVE se repetia en cada paragraph
      * de resultado; ahora se centraliza aqui.
      *----------------------------------------------------------------
       PUBLISH-OUTCOME.
           MOVE WS-OUTCOME-CODE TO APP-RETURN-CODE
           MOVE WS-OUTCOME-MESSAGE TO APP-MESSAGE.
