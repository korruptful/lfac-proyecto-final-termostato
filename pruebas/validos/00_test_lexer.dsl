// Prueba inicial del lexer
SET umbral = 25;
SET_TEMP 22.5;

IF umbral > 20 THEN
    HEATER_ON;
    ALERT "Temperatura ajustada";
ELSE
    COOLER_ON;
ENDIF

SHUTDOWN;