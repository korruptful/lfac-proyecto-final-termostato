// 04 — Programa integral con BEGIN/END anidado
// Cubre: BEGIN/END, anidamiento de IF dentro de REPEAT,
// comentarios, STRING, todos los tipos de literales y comandos.

// Inicializacion del sistema
SET objetivo = 22;
SET tolerancia = 1.5;
SET intentos = 4;

BEGIN
    LOG "Arranque del termostato";
    SET_TEMP objetivo;

    REPEAT intentos TIMES
        BEGIN
            READ_TEMP;
            IF objetivo - tolerancia > 0 THEN
                HEATER_ON;
                WAIT 3;
            ELSE
                COOLER_ON;
                WAIT 3;
            ENDIF
        END
    ENDREPEAT

    HEATER_OFF;
    COOLER_OFF;
    ALERT "Secuencia finalizada";
END

SHUTDOWN;
