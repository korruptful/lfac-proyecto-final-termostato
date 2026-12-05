// 05 — Comparaciones de igualdad y arranque condicional
// Cubre: operadores relacionales == y != (no usados en 02),
// NOT aplicado a una expresion compuesta, ALERT y LOG combinados,
// y un flujo realista de verificacion previa al arranque.

SET modo = 1;
SET lectura = 22;
SET objetivo = 24;

IF modo == 1 THEN
    LOG "Modo automatico activado";
    IF lectura != objetivo THEN
        IF NOT (lectura >= objetivo) THEN
            HEATER_ON;
            ALERT "Calentando hasta objetivo";
        ELSE
            COOLER_ON;
            ALERT "Enfriando hasta objetivo";
        ENDIF
    ELSE
        LOG "Temperatura ya en objetivo";
    ENDIF
ENDIF

WAIT 10;
HEATER_OFF;
COOLER_OFF;
SHUTDOWN;
