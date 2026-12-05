// 01 — ERROR LEXICO: caracter '$' ilegal en una expresion.
// El lexer debe reportar linea y columna del '$' y continuar
// con el resto del archivo (recuperacion con t.lexer.skip(1)).

SET temp = 20;
SET umbral = $ 15;
HEATER_ON;
