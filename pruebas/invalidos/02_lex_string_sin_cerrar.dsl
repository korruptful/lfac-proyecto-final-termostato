// 02 — ERROR LEXICO: cadena sin comilla de cierre.
// El patron t_STRING es "[^"\n]*"; al faltar la comilla final,
// las siguientes letras caen en t_error como caracteres sueltos.

SET x = 10;
ALERT "Mensaje incompleto;
HEATER_ON;
