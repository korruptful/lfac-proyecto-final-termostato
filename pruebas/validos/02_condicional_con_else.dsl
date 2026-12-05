// 02 — Condicional completa con ELSE y operadores logicos
// Cubre: IF/THEN/ELSE/ENDIF, AND, OR, NOT, operadores relacionales,
// comparacion de variables y booleanos TRUE/FALSE.

SET temp = 28;
SET minimo = 18;
SET maximo = 30;
SET alarma = FALSE;

IF temp > maximo OR temp < minimo THEN
    ALERT "Temperatura fuera de rango";
    SET alarma = TRUE;
ELSE
    IF temp >= 25 AND NOT alarma THEN
        COOLER_ON;
        LOG "Enfriando suavemente";
    ELSE
        HEATER_OFF;
        COOLER_OFF;
    ENDIF
ENDIF
