# Reflexión Individual — Abdullah Patel

**Rol:** Integrante 2 — Parser y AST  
**Pregunta asignada:** ¿Qué decisión de diseño tomarías distinto hoy?

---

Bueno, en este proyecto final me tocó ser el integrante 2, encargado de desarrollar el parser, definir la gramática EBNF del lenguaje del termostato y construir el AST (Árbol de Sintaxis Abstracta). Mi trabajo consistía en hacer que el compilador pudiera reconocer las instrucciones del lenguaje, comprobar que estuvieran correctamente escritas y convertirlas en una estructura que pudiera utilizar el integrante 3 para realizar la validación semántica y la simulación.

Una de las partes más importantes que trabajé fue la precedencia y asociatividad de operadores (DDR-06). Con esto aprendí que no basta con reconocer las operaciones matemáticas, sino que también hay que definir el orden en que deben ejecutarse. Por ejemplo, en `2 + 3 * 4`, el resultado debe ser 14 y no 20, porque la multiplicación tiene mayor precedencia que la suma. También trabajé en el problema del else colgante (DDR-07), donde aprendí que los condicionales anidados pueden generar ambigüedades si no se define correctamente cómo se relacionan los IF y los ELSE. Para solucionarlo se utilizó una estructura explícita con ENDIF.

Otra parte importante fue el diseño del AST (DDR-09), donde tuve que definir los diferentes tipos de nodos para representar las instrucciones, operaciones, variables y condicionales. Esto me permitió entender que el parser no solamente debe reconocer el código, sino también organizarlo para que las siguientes etapas puedan trabajar con él.

Si tuviera que tomar una decisión diferente hoy, dedicaría más tiempo a diseñar y probar la estructura del AST antes de comenzar a implementar el parser. Creo que tener definidos todos los nodos desde el principio habría facilitado la comunicación con el integrante 3 y la integración de las diferentes partes del proyecto.

Al final, este proyecto me ayudó a comprender mejor cómo funciona un compilador en la práctica y cómo se relacionan la gramática, el parser y el AST. También aprendí que no se trata solamente de utilizar la IA para obtener código, sino de entender las decisiones que se toman y saber explicar por qué se implementaron de esa manera.