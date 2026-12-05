# 📓 Bitácora de Decisiones de Diseño (DDR)

**Proyecto Final LFAC 2026** · Grupo 1IL-143

> **Nota del PDF:** "Incluir al menos dos entradas en las que la IA se equivocó
> o fue incompleta y explique cómo lo detectaron. Un error identificado y
> corregido demuestra más comprensión que veinte prompts exitosos."

---

## Plantilla por entrada

```
### DDR-NN · <título corto>
- **Fecha:** YYYY-MM-DD
- **Responsable:** Integrante N
- **Decisión:** <una frase clara>
- **Alternativas consideradas:**
    1. <opción A>
    2. <opción B>
- **Uso de IA:**
    - Herramienta/modelo: <ChatGPT/Claude/Gemini/...>
    - Prompt (resumen): <...>
    - Respuesta recibida (síntesis): <...>
- **Criterio de decisión:** <por qué se eligió esta alternativa>
- **Verificación:** <cómo se comprobó que funciona>
- **Revisión:** <¿la IA acertó? ¿en qué falló o quedó incompleta?>
```

---

## Entradas

### DDR-01 · Elección del sistema y alcance del DSL
- **Fecha:** 2026-12-04
- **Responsable:** <nombre>
- **Decisión:** <...>
- **Alternativas consideradas:**
    1. <...>
    2. <...>
- **Uso de IA:** <...>
- **Criterio de decisión:** <...>
- **Verificación:** <...>
- **Revisión:** <...>

### DDR-02 · Diseño de tokens y palabras reservadas
...

### DDR-03 · Precedencia y asociatividad de operadores
...

### DDR-04 · Resolución de conflicto shift/reduce en IF/ELSE
...

### DDR-05 · Estrategia de manejo de errores con línea y columna
...

### DDR-06 · Diseño del AST (tipos de nodo y recorrido en dos pasadas)
...

### DDR-07 · Validaciones semánticas elegidas
...

### DDR-10 · Wiring defensivo del pipeline en `main.py`
- **Fecha:** 2026-12-04
- **Responsable:** Integrante 4 (Edward Liu)
- **Decisión:** Los módulos `parser` y `semantica` se importan dentro de
  bloques `try/except` y su disponibilidad se marca con los flags
  `_PARSER_LISTO` y `_SEMANTICA_LISTA`. Si el objeto `parser.parser` o la
  clase `AnalizadorSemantico` todavía no existen, el pipeline imprime un
  aviso claro (`"⚠️ Parser aún no implementado"`) y hace `sys.exit(1)`.
- **Alternativas consideradas:**
    1. Dejar el `import` directo y que el programa reviente con `ImportError`
       hasta que los otros dos integrantes terminen.
    2. Comentar las fases 2 y 3 del pipeline y descomentar cuando estén listas.
    3. Importación defensiva con flags (elegida).
- **Uso de IA:** Ninguno — es una decisión de integración interna.
- **Criterio de decisión:** El calendario del grupo es paralelo
  (ROLES.md, calendario sáb 5 dic). Si el pipeline se cae por un
  `ImportError` mientras Abdullah o Chen aún no han commiteado nada, nadie
  puede probar sus propios programas `.dsl` contra el lexer. La opción (3)
  permite que las pruebas válidas e inválidas léxicas se sigan ejecutando
  aunque los otros módulos sean esqueletos.
- **Verificación:** Se corrió `python3 main.py` con: (a) sin argumentos,
  (b) archivo inexistente, (c) programa válido, (d) programa con error
  léxico, (e) `--debug` sobre programa válido. Los 5 casos devolvieron el
  exit code esperado (1 en todos los de error, mensajes correctos).
- **Revisión:** cuando Abdullah suba `parser = yacc.yacc()`, el flag se
  activa automáticamente y la fase 2 arranca sin tocar `main.py`.
  Si `parser.parse()` lanza una excepción no controlada, hoy escalaría.
  **TODO:** envolver la llamada en try/except cuando el parser esté estable.

### DDR-11 · Estrategia de los 10 programas de prueba
- **Fecha:** 2026-12-04
- **Responsable:** Integrante 4 (Edward Liu)
- **Decisión:** Se usan dos carpetas (`pruebas/validos/`, `pruebas/invalidos/`)
  con numeración `NN_<categoria>_<descripcion>.dsl`. En los inválidos el
  prefijo de categoría (`lex_`, `sint_`, `sem_`) indica la fase donde
  debe fallar, para poder correr el pipeline en modo regresión y
  verificar que cada error salga en la fase correcta.
  **Cobertura mínima garantizada:**
    - Válidos: expresiones aritméticas con precedencia, IF/THEN/ELSE con
      AND/OR/NOT, REPEAT/TIMES/ENDREPEAT, BEGIN/END anidado, comentarios,
      los 3 tipos de literales (number, string, bool).
    - Inválidos: 2 léxicos (caracter ilegal, string sin cerrar),
      1 sintáctico (IF sin ENDIF), 2 semánticos (variable no declarada,
      rango físico fuera de dominio + REPEAT/WAIT negativos).
- **Alternativas consideradas:**
    1. 1 solo archivo gigante por categoría.
    2. 10 archivos atómicos numerados (elegida).
    3. Un framework de pruebas tipo pytest con `subprocess.run`.
- **Criterio de decisión:** El PDF pide 5+5 programas explícitos para la
  defensa; la numeración y el prefijo permiten citarlos uno a uno en la
  sección 6.4.9 del informe técnico sin ambigüedad. Un framework pytest
  sería overkill para 3 días.
- **Verificación:** Los 5 válidos pasan el pipeline completo (lexer →
  parser → semántica → simulación) sin errores, verificado con
  `python3 main.py pruebas/validos/*.dsl --debug` tras integrar el
  parser y la semántica. Los 2 inválidos léxicos reportan el error en
  la línea/columna correcta. El inválido sintáctico aborta en la fase 2
  con mensaje descriptivo. Los 2 inválidos semánticos acumulan los
  errores y los reportan juntos antes de hacer `sys.exit(1)`.
- **Revisión:** la convención 5 válidos + 5 inválidos deja exactamente
  los diez programas que exige el PDF. Los archivos `00_test_lexer*`
  que existían durante el desarrollo del lexer se eliminaron del repo
  por ser redundantes con el `01_asignacion_y_comandos.dsl` y el
  `01_lex_caracter_ilegal.dsl`.

---

## Decisiones donde la IA se equivocó (mínimo 2)

### DDR-IA-01 · <título>
- **Qué propuso la IA:** <...>
- **Por qué estaba mal:** <...>
- **Cómo lo detectamos:** <prueba, caso límite, lectura de la documentación de PLY, etc.>
- **Corrección aplicada:** <...>

### DDR-IA-02 · <título>
...

### DDR-IA-03 · Validación de rango con dominio demasiado estrecho
- **Fecha:** 2026-12-04
- **Responsable:** Integrante 4 (Edward Liu)
- **Qué propuso la IA:** Durante el ejercicio B.3 del Anexo B se le
  solicitó a la IA una función en Python para validar semánticamente el
  argumento del comando `SET_TEMP`. La propuesta recibida validaba
  correctamente el tipo (incluyendo el caso tramposo de `bool` en
  Python) e incluía línea en el mensaje de error, pero fijaba el rango
  aceptable en 5 °C a 35 °C.
- **Por qué estaba mal:** El rango 5-35 °C corresponde a temperaturas
  de confort humano, no al dominio de un termostato real. Rechaza
  usos legítimos como ajustar una nevera a 2 °C o un congelador a
  -18 °C, y es incompatible con los programas de prueba que el equipo
  ya había escrito (p. ej. `05_sem_temp_fuera_de_rango.dsl` usa
  `SET_TEMP 500` como caso límite, pero la misma función también
  descartaría un `SET_TEMP 2` perfectamente válido). Además, la
  función no consulta la tabla de símbolos: si recibe un identificador
  no declarado emite un mensaje engañoso sobre el tipo ("debe ser
  numérica") en lugar de reportar la variable no declarada.
- **Cómo lo detectamos:** Se ejecutó la función tal cual la propuso
  la IA con tres entradas de prueba: `validar_temperatura(2, 3)`
  (nevera legítima), `validar_temperatura("objetivo", 7)` (variable
  no declarada) y `validar_temperatura(500, 10)` (control de rango
  evidente). Las dos primeras salidas confirmaron las fallas: el 2 °C
  fue rechazado como "fuera de rango" y el nombre de la variable
  disparó un mensaje sobre tipo que no correspondía al problema real.
  La ejecución completa se documenta en el Anexo B (Figura B.4).
- **Corrección aplicada:** El `AnalizadorSemantico` del proyecto
  adopta un rango físico más amplio y justificable (−50 °C a 100 °C,
  que cubre refrigeración industrial y aplicaciones domésticas) y
  separa la validación de rango de la validación de variable no
  declarada, cada una con su propio mensaje de error. Además, el
  analizador no se detiene al primer error: acumula todos los errores
  del AST y los reporta juntos antes de hacer `sys.exit(1)`, lo que
  se verifica con `pruebas/invalidos/05_sem_temp_fuera_de_rango.dsl`
  (tres errores semánticos reportados en una sola corrida).
- **Lección durable:** La IA produce código que "parece seguro" y que
  funciona para el caso evidente, pero no conoce el dominio físico del
  problema. Toda validación semántica sugerida por IA debe acompañarse
  de un programa de prueba que la rompa; si no existe un contraejemplo
  concreto, la validación se considera incompleta.
