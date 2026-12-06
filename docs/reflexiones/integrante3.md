# Reflexión individual — Jorge Chen (Integrante 3: Semántica y Simulación)

**Pregunta guía:** ¿Qué aprendiste que no habrías aprendido si la IA lo hacía todo?

En este proyecto tomé el rol de Integrante 3 (Semántica y Simulación) y me tocó coordinarme con Jose Luis en el lexer, Abdullah con el AST y Edward en main.py y las pruebas, aclarando de entrada el choque entre el encabezado de parser.py y ROLES.md sobre quién definía los nodos del AST.

Siendo honesto, yo no escribí el código: le pedí a la IA que armara semantica.py y Termostato / Interprete en main.py tomando el AST de Abdullah y los programas de prueba de Edward. Delegar casi todo me resolvió el apuro, pero también siento que dependí demasiado de lo que generó la IA; para la próxima me gustaría intentar escribir primero mi propia versión base antes de pedir ayuda.

Aun así, al leer el código y ver cómo corría aprendí cosas concretas que no habría captado solo mirando por encima:

- Guardar valores constantes en la tabla de símbolos (además del tipo) permite pillar errores antes de simular, como tener SET veces = -3; y usarlo en REPEAT.
- En _v_Repetir, _v_Si y _olvidar_valores, borrar (None) los valores de las variables que se tocan dentro de bucles o condicionales evita errores falsos cuando algo puede cambiar en ejecución.
- Usar el tipo desconocido para variables no declaradas evita errores en cascada, y acumular fallos deja ver varios problemas a la vez en lugar de frenarse en el primero.
- Hacer dos pasadas sin tocar el AST separa bien lo que se valida antes de correr de lo que solo pasa en ejecución (como dividir entre una variable que vale 0 en un bucle), y también deja ver puntos débiles como bool/int en Python, variables dentro de IF y rangos repetidos entre archivos.

Al final, la IA hizo el grueso del código, pero lo que me quedó fue entender qué hace cada pieza, por qué existen esas reglas y qué debería programar yo mismo la próxima vez.
