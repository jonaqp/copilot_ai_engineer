      *================================================================
      * COPYBOOK: ACCOUNT
      * Contrato de datos ACCOUNT-RECORD (46 bytes), origen:
      *   demo_host_migration/legacy_host/layouts/ACCOUNT.rec
      * Usado por ACCTUPD (y, por contrato compartido, por BALQRY y
      * BATCHSETTLE, que NO fueron migrados en esta unidad).
      * NOTA: el layout fuente no especifica encoding ni representacion
      * fisica del signo (overpunch/separado/COMP-3); se usa USAGE
      * DISPLAY por defecto sin inventar packing. Confirmar con el
      * equipo funcional si el HOST real usaba otro formato.
      *================================================================
       01  ACCOUNT-RECORD.
           05  ACCT-ID               PIC X(10).
           05  ACCT-STATUS           PIC X.
               88  ACCOUNT-ACTIVE    VALUE 'A'.
               88  ACCOUNT-CLOSED    VALUE 'C'.
           05  ACCT-BALANCE          PIC S9(9)V99.
           05  TXN-TYPE              PIC X.
               88  TXN-CREDIT        VALUE 'C'.
               88  TXN-DEBIT         VALUE 'D'.
           05  TXN-AMOUNT            PIC 9(7)V99.
           05  APP-RETURN-CODE       PIC 99.
           05  APP-MESSAGE           PIC X(12).
