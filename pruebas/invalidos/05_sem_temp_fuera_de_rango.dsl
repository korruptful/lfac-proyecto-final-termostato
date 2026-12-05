// 05 — ERROR SEMANTICO: SET_TEMP fuera del rango fisico aceptable
// y REPEAT con numero negativo (dos violaciones del dominio).
// El analizador semantico debe reportar ambos errores juntos.

SET temp = 50;
SET_TEMP 500;          // fuera de rango: termostato no soporta 500 C
SET veces = -3;
REPEAT veces TIMES     // REPEAT negativo no tiene sentido fisico
    HEATER_ON;
    WAIT -2;           // WAIT con tiempo negativo
ENDREPEAT

SHUTDOWN;
