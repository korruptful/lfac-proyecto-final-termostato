// 04 — ERROR SEMANTICO: uso de variable no declarada.
// La variable 'umbral' se referencia sin haber hecho SET previo.
// El analizador semantico debe reportarlo con linea y continuar
// acumulando errores (no abortar al primero).

SET temp = 23;

IF temp > umbral THEN
    HEATER_ON;
ELSE
    COOLER_ON;
ENDIF

SET_TEMP objetivo;
SHUTDOWN;
