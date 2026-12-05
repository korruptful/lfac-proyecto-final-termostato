// 03 — ERROR SINTACTICO: IF sin ENDIF.
// El parser debe reportar fin de archivo inesperado dentro del IF
// y recuperarse con parser.errok() si es posible.

SET temp = 25;

IF temp > 20 THEN
    HEATER_ON;
    ALERT "Calentando";

SHUTDOWN;
