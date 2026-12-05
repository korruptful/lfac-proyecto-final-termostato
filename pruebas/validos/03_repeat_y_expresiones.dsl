// 03 — Bucle REPEAT con expresiones aritmeticas y precedencia
// Cubre: REPEAT/TIMES/ENDREPEAT, precedencia *, /, +, -,
// parentesis, actualizacion de variable dentro del bucle.

SET ciclos = 3;
SET base = 20;
SET incremento = (10 - 4) / 2;

REPEAT ciclos TIMES
    SET base = base + incremento;
    SET_TEMP base;
    HEATER_ON;
    WAIT 2;
    HEATER_OFF;
    LOG "Ciclo completado";
ENDREPEAT

READ_TEMP;
SHUTDOWN;
