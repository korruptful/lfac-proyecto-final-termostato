// 01 — Asignación de variables y comandos básicos del dominio
// Cubre: SET con número, SET con expresión aritmética,
// comandos sin argumento, comandos con argumento, SHUTDOWN.

SET objetivo = 24;
SET margen = 2 + 1;

SET_TEMP objetivo;
SET_THRESHOLD margen;

HEATER_ON;
WAIT 5;
HEATER_OFF;

LOG "Prueba basica completada";
SHUTDOWN;
