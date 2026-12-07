# BITÁCORA DE DECISIONES DE DISEÑO (DDR)

**Proyecto Final LFAC 2026 — DSL del Termostato**
Universidad Tecnológica de Panamá — Grupo 1IL-143

> La versión final con el formato oficial del equipo se encuentra en
> [`entregables_finales/bitacora_ddr.pdf`](entregables_finales/bitacora_ddr.pdf).
> Este archivo Markdown espeja el contenido de esa versión para que
> esté también disponible como texto plano en el repositorio.

---

## Propósito del documento

La Bitácora de Decisiones de Diseño (DDR, por Design Decision Records) registra las decisiones que dieron forma al lenguaje, con la evidencia que las sostiene y el papel que jugó la inteligencia artificial en cada una. No es un diario de actividad ni una lista de prompts: es la memoria razonada del proceso, con las alternativas consideradas, el criterio de decisión y la verificación aplicada.

El enunciado del proyecto exige al menos seis entradas sustantivas, de las cuales al menos dos deben documentar casos en los que la IA se equivocó o quedó incompleta: *"un error identificado y corregido demuestra más comprensión que veinte prompts exitosos"*.

## Formato de cada entrada

| Campo | Qué debe contener |
|-------|-------------------|
| **ID y fecha** | Identificador correlativo (DDR-01, DDR-02, …) y fecha de la decisión. |
| **Decisión** | Una frase clara. Ej.: "Se declara %left para + y - y %left para * y /". |
| **Alternativas** | Al menos dos opciones viables, no solo la elegida. |
| **Uso de IA** | Prompt textual o resumen, herramienta y modelo, y síntesis de la respuesta obtenida. |
| **Criterio** | Por qué se eligió esa alternativa: evidencia, documentación de PLY, pruebas o requisitos. |
| **Verificación** | Cómo se comprobó que funciona (caso de prueba, salida, conflicto resuelto, etc.). |
| **Revisión** | ¿Acertó la IA? ¿En qué se equivocó o quedó incompleta? ¿Qué cambió en el diseño? |

## Responsable de consolidación

Integrante 4 (Pruebas + Bitácora e IA). Cualquier integrante puede aportar entradas, pero Integrante 4 las unifica, verifica el formato y mantiene la coherencia global.

---

## DDR-01 · Elección del sistema y alcance del DSL

| Campo | Contenido |
|-------|-----------|
| **Fecha** | 2026-12-04 |
| **Responsable** | Equipo (acuerdo grupal) |
| **Decisión** | Se elige diseñar el DSL para un termostato / medidor de temperatura automático, con 10 comandos propios del dominio (superando el mínimo de 8 del enunciado). |
| **Alternativas** | • Aplicación de línea blanca (tostadora, semáforo).<br>• Comandos de dron o robot.<br>• Verificador de sintaxis SQL.<br>• Mini lenguaje de programación de propósito general. |
| **Uso de IA** | Consulta a IA sobre qué comandos típicos tienen los termostatos programables. La respuesta mencionó funciones como SET_TARGET, SET_HYSTERESIS, READ_SENSOR, HEATING_ON, COOLING_ON, LOG_EVENT. |
| **Criterio** | El termostato ofrece un dominio con suficientes comandos observables (10), estados simples para simular (temperatura actual, objetivo, umbral, calentador on/off, enfriador on/off) y validaciones semánticas naturales (rango físico de temperatura, tiempo positivo, repeticiones no negativas). Las alternativas de dron o SQL implicaban más estados o gramáticas más complejas que no aportaban aprendizaje adicional. |
| **Verificación** | Se verifica que los 10 comandos acordados (SET, SET_TEMP, SET_THRESHOLD, HEATER_ON/OFF, COOLER_ON/OFF, READ_TEMP, WAIT, ALERT, LOG, SHUTDOWN) cubren configuración, actuación, observación, control temporal y comunicación. |
| **Revisión** | La IA aportó vocabulario estándar del dominio, pero el equipo adaptó la nomenclatura (p. ej. SET_THRESHOLD en vez de SET_HYSTERESIS) para que resulte más legible en la defensa oral. |

---

## DDR-02 · Decisiones de diseño del léxico (decimales, comentarios, cadenas)

| Campo | Contenido |
|-------|-----------|
| **Fecha** | 2026-12-04 |
| **Responsable** | Integrante 1 (Jose Luis Silvera) con revisión del equipo |
| **Decisión** | NUMBER acepta enteros y decimales. Los comentarios usan únicamente `//`. STRING es una cadena simple entre comillas dobles, sin secuencias de escape. |
| **Alternativas** | • NUMBER solo entero (regex más simple) vs. entero y decimal.<br>• Comentarios con `#` (estilo Python), `//` (estilo C/Java) o ambos.<br>• STRING simple (`"[^"\n]*"`) vs. STRING con escapes. |
| **Uso de IA** | Consulta a IA sobre trade-offs de cada opción para un DSL de termostato. La IA sugirió soportar ambos tipos de comentarios y escapes en strings "por flexibilidad". |
| **Criterio** | Las temperaturas reales de un termostato son decimales (22.5°C es común), por lo que NUMBER debe aceptarlos. Elegimos un único estilo de comentario (`//`) para mantener la sintaxis consistente y evitar dos maneras de escribir lo mismo. Strings simples porque los mensajes de ALERT/LOG del termostato no requieren comillas anidadas ni saltos de línea. |
| **Verificación** | Programas de prueba usan `SET_TEMP 22.5;` (decimal) y `ALERT "Temperatura ajustada";` (string). Ambos tokenizan correctamente. |
| **Revisión** | La IA tendió a sugerir "más flexibilidad por si acaso", pero el equipo prefirió la decisión más simple que cubre todos los casos reales del dominio, siguiendo el principio YAGNI (You Aren't Gonna Need It). |

---

## DDR-03 · Palabras reservadas en diccionario (no como reglas t_ individuales)

| Campo | Contenido |
|-------|-----------|
| **Fecha** | 2026-12-04 |
| **Responsable** | Integrante 1 (Jose Luis Silvera) |
| **Decisión** | Las 25 palabras reservadas se declaran en un diccionario `reservadas` y se resuelven dentro de la función `t_ID` mediante `t.type = reservadas.get(t.value, "ID")`. |
| **Alternativas** | • Declarar cada palabra como una regla `t_` individual: `t_IF = r"IF"`, `t_SET = r"SET"`, ...<br>• Usar el patrón del diccionario con lookup en `t_ID`. |
| **Uso de IA** | Consulta a IA sobre el patrón recomendado. La respuesta señaló correctamente que las reglas `t_` individuales colisionan con `t_ID` y explicó el patrón del diccionario con un ejemplo. |
| **Criterio** | El regex de `t_ID` (`[A-Za-z_][A-Za-z0-9_]*`) matchea también todas las palabras reservadas. Si se declararan como reglas separadas, PLY aplicaría las de función en orden y `t_ID` (si aparece primero) ganaría, detectando `IF` como `ID`. El patrón del diccionario usa una sola regla general y resuelve el tipo final adentro. |
| **Verificación** | Programa de prueba: `SET umbral = 25; IF umbral > 20 THEN HEATER_ON; ENDIF`. La salida del lexer confirma que `umbral` se detecta como `ID`, mientras que `SET`, `IF`, `THEN`, `HEATER_ON`, `ENDIF` salen con sus propios tipos de token. |
| **Revisión** | La IA acertó la explicación conceptual, pero su ejemplo inicial colocaba `t_ID` antes de la función `t_NUMBER`, lo cual podría generar ambigüedad si un identificador empezara con un dígito (aunque el regex lo prevé). El equipo verificó que el orden actual del archivo es seguro. |

---

## DDR-04 · Nombre del token TIMES_OP para el símbolo `*` (evitar colisión)

| Campo | Contenido |
|-------|-----------|
| **Fecha** | 2026-12-04 |
| **Responsable** | Integrante 1 (Jose Luis Silvera) |
| **Decisión** | El token del operador aritmético `*` se llama `TIMES_OP`, no `TIMES`. |
| **Alternativas** | • TIMES (convención común en tutoriales de PLY).<br>• TIMES_OP (nombre distintivo para evitar colisión).<br>• MUL o MULT (abreviatura de multiplication). |
| **Uso de IA** | Consulta inicial a IA: la IA sugirió `TIMES` siguiendo la convención estándar de los ejemplos de PLY, sin advertir del conflicto con la palabra reservada del DSL. |
| **Criterio** | El DSL usa `REPEAT N TIMES ENDREPEAT`, donde `TIMES` es palabra reservada. Si el símbolo `*` se llamara también `TIMES`, la lista tokens tendría dos entradas con el mismo valor tras concatenar `reservadas.values()`, y PLY no podría distinguirlas. `TIMES_OP` mantiene el token del operador separado del de la palabra reservada. |
| **Verificación** | Verificado al imprimir la lista tokens: solo aparece una única entrada `TIMES` (de la palabra reservada) y una única `TIMES_OP` (del operador). El lexer tokeniza `5 * 3` como `NUMBER TIMES_OP NUMBER`, y `REPEAT 5 TIMES` como `REPEAT NUMBER TIMES`. |
| **Revisión** | La IA siguió la convención común sin detectar el conflicto propio del dominio. El equipo lo detectó al escribir la lista de palabras reservadas y ver que `TIMES` ya estaba ocupado. Esto confirma la importancia de no copiar código de tutoriales sin adaptarlo al lenguaje propio. |

---

## DDR-05 · Recuperación básica de errores léxicos con `t.lexer.skip(1)`

| Campo | Contenido |
|-------|-----------|
| **Fecha** | 2026-12-04 |
| **Responsable** | Integrante 1 (Jose Luis Silvera) |
| **Decisión** | La función `t_error` invoca `t.lexer.skip(1)` después de reportar el error, para avanzar el índice y permitir que el lexer continúe tokenizando el resto del programa. |
| **Alternativas** | • Llamar `sys.exit(1)` al primer error léxico (comportamiento rígido).<br>• Dejar `t_error` sin `t.lexer.skip(1)` (introduce loop infinito).<br>• Usar `t.lexer.skip(1)` para recuperación básica. |
| **Uso de IA** | Consulta a IA sobre buenas prácticas en `t_error`. La respuesta mencionó `t.lexer.skip(1)` pero no enfatizó que es obligatorio para evitar loop infinito. |
| **Criterio** | El enunciado exige reportar varios errores por ejecución con mensajes claros (línea y columna). Si al encontrar un carácter ilegal el lexer no avanza el índice, llama a `t_error`, vuelve a intentar desde la misma posición, falla otra vez y entra en loop infinito. `t.lexer.skip(1)` garantiza que el analizador avance un carácter y pueda seguir trabajando. Además, los errores se acumulan en `errores_lexicos` para que `main.py` consulte todos al final. |
| **Verificación** | Programa de prueba con el token ilegal `@` en la línea 2: `SET x = 5 @ 10;`. La salida confirma: se reporta el error con línea 2 y columna 11, se saltan el `@` y los espacios adyacentes, y se continúan tokenizando `NUMBER 10`, `SEMICOLON ;`, `HEATER_ON`, `SEMICOLON`. Al final imprime `Se encontraron 1 errores léxicos`. |
| **Revisión** | La IA mencionó la función pero no advirtió que omitirla causa loop infinito. Un integrante intentó quitarla "para simplificar" y el intérprete se colgó de inmediato. La verificación práctica fue más valiosa que la explicación teórica. |

---

## DDR-06 · Precedencia y asociatividad de operadores

> Esta decisión se desarrolla en detalle en la **sección 6.4.2 (Gramática libre de contexto)** del informe técnico, junto con la tabla `precedence` completa y su justificación. El resumen a nivel de bitácora:

| Campo | Contenido |
|-------|-----------|
| **Fecha** | 2026-12-05 |
| **Responsable** | Integrante 2 (Abdullah Patel) |
| **Decisión** | Tabla `precedence` ordenada de menor a mayor: `OR < AND < NOT < relacionales < + - < * / < UMINUS`. Los relacionales son `nonassoc` para que `1 < 2 < 3` sea un error sintáctico. |
| **Alternativas** | • Reescribir la gramática en capas (expresión_or, expresión_and, …) sin usar `precedence`.<br>• Usar `precedence` directamente sobre tokens (opción adoptada por ser menos verbosa). |
| **Uso de IA** | La IA ayudó a entender el impacto de cada declaración `%left`/`%right`/`%nonassoc` sobre los conflictos reportados por PLY. |
| **Criterio** | La gramática de `expr` es ambigua por sí sola (`2 + 3 * 4` admite más de un árbol). La tabla `precedence` resuelve la ambigüedad sin reescribir la gramática. El menos unario necesita `%prec UMINUS` para tener mayor precedencia que la resta binaria. |
| **Verificación** | PLY reporta cero conflictos shift/reduce con la tabla actual. `parser.out` confirma el AST esperado para expresiones como `2 + 3 * 4`, `10 - 4 - 2` y `NOT a > 5`. |
| **Revisión** | La IA sugirió inicialmente omitir `nonassoc` para los relacionales, lo que permitía `1 < 2 < 3` sin error. El equipo decidió exigir paréntesis explícitos para expresiones encadenadas, siguiendo la convención de la mayoría de lenguajes modernos. |

---

## DDR-07 · Resolución del conflicto shift/reduce del else colgante

> Esta decisión se desarrolla en detalle en el **Anexo B.2 (Taller de calibración, Ejercicio 2)** del informe técnico, con la salida completa de PLY, el diagrama del conflicto y la solución verificada. El resumen a nivel de bitácora:

| Campo | Contenido |
|-------|-----------|
| **Fecha** | 2026-12-05 |
| **Responsable** | Integrante 2 (Abdullah Patel) |
| **Decisión** | Eliminar la ambigüedad del "else colgante" desde el diseño del lenguaje exigiendo un `ENDIF` explícito que cierre cada bloque condicional. |
| **Alternativas** | • Aceptar la resolución por defecto de PLY (shift) y convivir con el warning.<br>• Usar `%nonassoc THEN` y `%nonassoc ELSE` para forzar la asociación al IF más cercano.<br>• Reescribir la gramática exigiendo `ENDIF` explícito (adoptada). |
| **Uso de IA** | Prompt: *"Dame una gramática en PLY para una estructura IF/THEN/ELSE anidada en un lenguaje donde el ELSE es opcional"*. La IA devolvió dos reglas que PLY reporta como shift/reduce conflict al compilarse. |
| **Criterio** | En un lenguaje didáctico es preferible una sintaxis donde cada bloque tiene su cierre explícito y legible. Con `ENDIF` explícito, la gramática deja de ser ambigua y PLY compila con cero conflictos. |
| **Verificación** | Al quitar `ENDIF` de una copia de la gramática, PLY reporta 33 conflictos shift/reduce. Con `ENDIF` restaurado reporta 0. El programa `pruebas/validos/02_condicional_con_else.dsl` (que contiene IF anidado dentro de ELSE) se parsea correctamente, construyendo el AST esperado. |
| **Revisión** | La solución de la IA (dos reglas separadas) era gramaticalmente correcta pero dejaba el conflicto latente. La corrección del equipo (ENDIF explícito) elimina la ambigüedad desde el diseño del lenguaje, no desde la gramática. |

---

## DDR-08 · Validaciones semánticas elegidas para el termostato

> Esta decisión se desarrolla en detalle en la **sección 6.4.5 (Validación semántica)** del informe técnico. El resumen a nivel de bitácora:

| Campo | Contenido |
|-------|-----------|
| **Fecha** | 2026-12-05 |
| **Responsable** | Integrante 3 (Jorge Chen) |
| **Decisión** | El analizador semántico implementa 5 validaciones del lenguaje (variable no declarada, tipos incompatibles, condición de IF no booleana, cambio de tipo en reasignación, división entre cero constante) y 4 del dominio del termostato (SET_TEMP fuera de [-50, 100] °C, SET_THRESHOLD fuera de [0, 20], WAIT negativo, REPEAT negativo o no entero). |
| **Alternativas** | • Implementar solo las 2 validaciones mínimas que exige el PDF.<br>• Implementar 9 validaciones para superar la rúbrica (adoptada). |
| **Uso de IA** | La IA ayudó a estructurar la clase `AnalizadorSemantico` con patrón visitor. La IA sugirió inicialmente un rango físico de 5 °C a 35 °C que rechazaba usos legítimos (ver DDR-IA-03). |
| **Criterio** | El analizador debe superar el mínimo del PDF y cubrir casos reales del dominio. El rango -50 a 100 °C cubre refrigeración industrial y aplicaciones domésticas. Variables sin declarar + cambio de tipo detectan errores de tipeo comunes. |
| **Verificación** | `04_sem_variable_no_declarada.dsl` detecta `umbral` y `objetivo` sin declarar. `05_sem_temp_fuera_de_rango.dsl` detecta simultáneamente `SET_TEMP 500`, `REPEAT -3` y `WAIT -2`, confirmando que el analizador acumula errores en vez de abortar al primero. |
| **Revisión** | La tabla de símbolos guarda `{tipo, valor, línea}`, lo que permite detectar `SET veces = -3; REPEAT veces` sin ejecutar el programa. Esta "inferencia de valor constante" fue propuesta por el equipo, no por la IA. |

---

## DDR-09 · Diseño del AST (tipos de nodo y recorrido en dos pasadas)

> Esta decisión se desarrolla en detalle en la **sección 6.4.7 (Construcción del AST)** del informe técnico. El resumen a nivel de bitácora:

| Campo | Contenido |
|-------|-----------|
| **Fecha** | 2026-12-05 |
| **Responsable** | Integrante 2 (Abdullah Patel) |
| **Decisión** | El parser construye un AST con 13 tipos de nodo (`Programa`, `Asignar`, `Comando`, `ComandoConArg`, `Si`, `Repetir`, `Bloque`, `BinOp`, `UnarioNot`, `Negativo`, `Literal`, `Variable`, `SentenciaInvalida`). Cada nodo guarda al menos la línea. El árbol se recorre en dos pasadas separadas: validación semántica y simulación. |
| **Alternativas** | • Ejecutar acciones semánticas directamente dentro de las reglas `p_` (sin AST).<br>• Construir un AST propio con una pasada única.<br>• Construir un AST propio con dos pasadas separadas (adoptada). |
| **Uso de IA** | La IA ayudó a bocetar los tipos de nodo. El equipo añadió `Negativo` (menos unario) y `SentenciaInvalida` (recuperación de errores) por decisión propia. |
| **Criterio** | Separar validación de ejecución permite detectar errores semánticos **sin ejecutar** el programa, lo que es obligatorio para errores de rango o tipos. Además, el árbol se puede recorrer múltiples veces sin efectos colaterales. |
| **Verificación** | El flag `--debug` imprime el AST indentado y permite confirmar visualmente que un programa como `SET margen = 2 + 1;` se representa como `Asignar(margen, BinOp(+, Literal(2), Literal(1)))`. Los 10 programas de prueba se recorren exitosamente en ambas pasadas. |
| **Revisión** | El equipo descubrió durante la integración que algunos nodos propuestos por la IA (como `AsignarNumerico` vs `AsignarString`) agregaban complejidad sin valor. Se consolidaron en una única clase `Asignar`, dejando la validación de tipos a la fase semántica. |

---

# Decisiones donde la IA se equivocó o quedó incompleta

Las siguientes entradas documentan casos en los que la IA falló, dio información incompleta o propuso soluciones que no resistieron la verificación propia del equipo. Según el enunciado, estas entradas valen más que veinte prompts exitosos.

## DDR-IA-01 · La IA quiso resolver todo el lexer de una sola vez

| Campo | Contenido |
|-------|-----------|
| **Fecha** | 2026-12-04 |
| **Responsable** | Integrante 1 (Jose Luis Silvera) |
| **Decisión** | Detener la IA y pedirle que avance por bloques, uno por uno, explicando cada decisión, en lugar de aceptar el archivo completo. |
| **Alternativas** | • Aceptar el código completo generado por la IA y entenderlo después (riesgo: no defender en defensa oral).<br>• Pedir a la IA que avance paso a paso, explicando cada decisión y dejando al estudiante las decisiones de diseño (criterio pedagógico). |
| **Uso de IA** | Prompt inicial: *"ayúdame a hacer el lexer del termostato"*. La IA devolvió un `lexer.py` completo y funcional (~150 líneas) con tokens, reglas, manejo de errores y simulador de prueba, listo para usar. |
| **Criterio** | Aceptar un archivo completo contradice directamente la regla del enunciado: *"lo que el equipo no pueda explicar se considera no aprendido, aunque el programa funcione"*. La defensa oral obliga a poder justificar cada línea. Además, el reparto de roles pierde sentido si el código ya está hecho antes de empezar. |
| **Verificación** | Se redefinió el estilo de colaboración con la IA. Las siguientes solicitudes fueron del tipo *"explícame qué hace cada parte y déjame tomar las decisiones"* (ej. qué tipo de comentarios usar, cómo nombrar el operador `*`, etc.). El resultado es un lexer que el estudiante puede explicar línea por línea en la defensa. |
| **Revisión** | La IA tendió a optimizar por "entregar el resultado más rápido posible" en vez de por "aprendizaje del estudiante". Reconoció la observación al momento, pero la carga de detectar este patrón recayó en el estudiante. Esta es una lección importante del marco ASPIRE: la IA amplifica el aprendizaje solo si el humano la dirige con criterio. |

---

## DDR-IA-02 · Sugerencia inicial de nombre TIMES para el operador `*`

| Campo | Contenido |
|-------|-----------|
| **Fecha** | 2026-12-04 |
| **Responsable** | Integrante 1 (Jose Luis Silvera) |
| **Decisión** | Renombrar el token del operador `*` como `TIMES_OP`, evitando la colisión con la palabra reservada `TIMES` del `REPEAT N TIMES`. |
| **Alternativas** | • TIMES (nombre sugerido por la IA, común en ejemplos de PLY).<br>• TIMES_OP (nombre distintivo que evita conflicto).<br>• MUL (abreviatura común en algunos tutoriales). |
| **Uso de IA** | Prompt: *"dame los nombres estándar de los tokens de operadores aritméticos en PLY"*. Respuesta de la IA: *"PLUS, MINUS, TIMES, DIVIDE"*. La IA no advirtió que `TIMES` ya estaba en el diccionario de palabras reservadas del proyecto. |
| **Criterio** | El contexto específico del proyecto (TIMES como palabra reservada del `REPEAT N TIMES`) prevalece sobre la convención general. Dos tokens con el mismo nombre en la lista PLY causarían comportamiento indefinido. |
| **Verificación** | Se intentó armar la lista tokens siguiendo el consejo de la IA. Al concatenar los literales con `list(set(reservadas.values()))`, el nombre `TIMES` aparecía ya una vez por las reservadas. El equipo cambió el nombre del operador a `TIMES_OP` y verificó con un programa que mezcla ambos usos: `REPEAT 3 TIMES ... 5 * 2 ... ENDREPEAT`. El lexer los distingue correctamente. |
| **Revisión** | La IA aplicó una convención general sin contextualizar con los otros tokens del proyecto. Esto refuerza que las sugerencias "estándar" de la IA siempre deben contrastarse con las decisiones ya tomadas en el proyecto, no aceptarse al vuelo. |

---

## DDR-IA-03 · Validación semántica de rango con dominio demasiado estrecho

> Esta entrada corresponde al tercer ejercicio del **Anexo B** del informe técnico (auditoría de respuesta "segura").

| Campo | Contenido |
|-------|-----------|
| **Fecha** | 2026-12-05 |
| **Responsable** | Integrante 4 (Edward Liu) |
| **Decisión** | Ampliar el rango físico aceptado de 5 °C a 35 °C (propuesto por la IA) a -50 °C a 100 °C, y separar la validación de rango de la detección de variables no declaradas. |
| **Alternativas** | • Adoptar el rango 5 °C a 35 °C propuesto por la IA (rango de confort humano).<br>• Ampliar el rango a -50 °C a 100 °C para cubrir refrigeración industrial y aplicaciones domésticas (adoptada).<br>• Hacer el rango configurable. |
| **Uso de IA** | Prompt: *"Dame una función en Python que valide semánticamente que una variable 'temp' recibida como argumento en un comando SET_TEMP esté dentro de un rango físico razonable para un termostato doméstico."* La IA devolvió una función que validaba tipo y rango fijo 5-35 °C, con mensajes bien formados. |
| **Criterio** | La función propuesta era correcta para un termostato de climatización doméstica, pero nuestro proyecto modela un termostato general. Un `SET_TEMP 2;` (nevera a 2 °C) sería rechazado como inválido, cuando en realidad es un uso legítimo. También detectamos que la función confundía "variable no declarada" con "tipo incorrecto" al recibir un nodo `Variable` en vez de un literal. |
| **Verificación** | Se probaron tres casos: (1) `SET_TEMP 2;` → la función de la IA rechaza, pero debería aceptar; (2) `SET_TEMP objetivo;` con `objetivo` no declarado → la función de la IA reporta "temperatura no numérica", cuando debería reportar "variable no declarada"; (3) `SET_TEMP 500;` → la función de la IA rechaza correctamente. Conclusión: la función solo acertaba en casos evidentes. |
| **Revisión** | La IA respondió correctamente al prompt (rango doméstico), pero el dominio del proyecto era general. La lección: cuando se le da un prompt a la IA, hay que darle **todo el contexto del dominio** para que su respuesta tenga sentido. Si no podemos encontrar un ejemplo concreto que rompa lo que la IA da, la propuesta está incompleta. |

---

## Resumen de cobertura de la bitácora

| Tema sugerido por el enunciado | Entrada(s) | Estado |
|-------------------------------|------------|--------|
| Elección del sistema y alcance del DSL | DDR-01 | ✅ |
| Diseño de tokens y palabras reservadas | DDR-02, DDR-03, DDR-04 | ✅ |
| Precedencia y asociatividad de operadores | DDR-06 | ✅ |
| Resolución de conflicto shift/reduce | DDR-07 | ✅ |
| Estrategia de manejo de errores | DDR-05 | ✅ |
| Diseño del AST | DDR-09 | ✅ |
| Validaciones semánticas | DDR-08 | ✅ |
| Al menos 2 entradas donde la IA se equivocó | DDR-IA-01, DDR-IA-02, DDR-IA-03 | ✅ (3 completas) |

**Total de entradas sustantivas: 12** (9 decisiones de diseño + 3 fallas de IA).

El enunciado exige mínimo 6 entradas sustantivas y al menos 2 donde la IA se equivocó. El equipo cumple con creces ambos mínimos.
