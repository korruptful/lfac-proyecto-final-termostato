# Anexo A · Ficha de análisis de la tarea (Fase Assess)

**Proyecto Final LFAC 2026** · Grupo 1IL-143

> Antes de escribir código, analizamos la tarea como un problema de diseño
> y decidimos en qué momentos la IA ayuda a aprender y en cuáles lo sustituye.

## 1. Tabla de subtareas con semáforo

🟢 = IA libre, 🟡 = IA con verificación, 🔴 = sin IA (diseño propio)

| Subtarea | Semáforo | Justificación |
|----------|----------|---------------|
| Elección del sistema | 🔴 | Define la identidad del proyecto y la narrativa de la defensa. Debe surgir del equipo para que todos puedan justificar las decisiones del dominio (por qué termostato y no otro). |
| Definición de tokens | 🟡 | La IA ayuda a completar categorías obvias (operadores, delimitadores), pero el conjunto de comandos del dominio (`HEATER_ON`, `SET_TEMP`, etc.) lo acuerda el equipo. Cada token propuesto se verifica contra la gramática antes de agregarlo. |
| Gramática EBNF | 🔴 | Es el corazón del lenguaje y lo que el profesor evalúa en la defensa. Una gramática copiada no se puede explicar y dispara conflictos shift/reduce que el equipo no sabe resolver. |
| Precedencia de operadores | 🟡 | La IA propone un orden estándar (OR < AND < NOT < relacionales < aritméticos); el equipo verifica cada nivel contra ejemplos propios (ej. `a OR b AND c` debe parsear como `a OR (b AND c)`). |
| Validaciones semánticas | 🔴 | Son específicas del dominio del termostato (rango físico de temperatura, WAIT no negativo). Deben pensarse desde el modelo físico, no desde patrones genéricos. |
| Mensajes de error | 🟢 | Pulir la redacción de los mensajes (claridad en línea/columna, tono útil) no cambia la lógica y la IA ayuda a hacerlos consistentes. |
| Pruebas | 🟢 | La IA puede sugerir casos límite y combinaciones; el equipo elige cuáles son representativos del dominio y los escribe. |
| Simulación | 🟡 | La IA ayuda con la estructura del patrón visitor; la lógica del termostato (cómo interactúan calentador/enfriador/umbral) la diseña el equipo. |
| Informe (redacción) | 🟡 | La IA ayuda a pulir párrafos y tablas; el contenido técnico proviene del código y las decisiones del equipo. Nunca se usa para redactar las reflexiones individuales. |

## 2. Riesgos identificados y mitigación

1. **Riesgo:** Dependencia excesiva en la IA para la gramática EBNF. Una gramática generada por un modelo puede introducir conflictos que ningún integrante entiende, y en la defensa oral el profesor pide justificar cada producción.
   **Mitigación:** La gramática se diseña en papel por el Integrante 2 antes de abrir cualquier chat. La IA se consulta solo para explicar comportamientos de PLY, no para proponer la gramática.

2. **Riesgo:** Código funcional que ningún integrante puede explicar. Es la "regla de oro" explícita del PDF y la razón principal de rechazo del trabajo.
   **Mitigación:** Pre-defensa interna el domingo 6 dic: cada integrante explica su parte al resto. Si alguien no puede explicarla, se refactoriza o se comentan los pasajes copiados antes de la entrega.

3. **Riesgo:** Falsas validaciones semánticas sugeridas por la IA. Un modelo puede proponer una validación que se ejecuta, pero no detecta el caso límite real (ej. `SET_TEMP -273` que la IA no considera inválido). La prueba pasa, la defensa no.
   **Mitigación:** Cada validación semántica va acompañada de un programa inválido en `pruebas/invalidos/` que la dispara. Si no hay un caso de prueba que la rompa sin la validación, la validación se considera incompleta.

4. **Riesgo:** Pérdida de trazabilidad del uso de IA. Si no se registra el prompt en el momento, al final de la semana nadie recuerda qué pidió, qué respondió el modelo y qué se verificó.
   **Mitigación:** La bitácora DDR se lleva en vivo (no al final). Cada vez que un integrante hace un commit técnico importante, el Integrante 4 agrega la entrada correspondiente el mismo día.

## 3. Primeros prompts de reconocimiento

### Prompt 1 — Sobre PLY
> **TODO (pegar prompt real enviado durante la Fase Assess):**
> Ejemplo de forma esperada: "Explicá cómo funciona la precedencia en PLY
> y qué diferencia hay entre `%left`, `%right` y `%nonassoc`, con ejemplos
> aplicados a operadores aritméticos y relacionales."

**Respuesta sintetizada:** TODO — resumir en 2-3 líneas lo que respondió la IA, sin copiar el texto completo.

**Lo que aportó vs. lo que faltó:** TODO — qué conceptos aclararon, qué parte quedó incompleta o incorrecta (si el modelo mezcló versiones de PLY, si omitió casos, etc.).

### Prompt 2 — Sobre el dominio
> **TODO (pegar prompt real enviado durante la Fase Assess):**
> Ejemplo de forma esperada: "¿Qué comandos típicos tiene el firmware de
> un termostato doméstico? Listá al menos 10 operaciones que debería
> soportar un lenguaje de script para ese dominio."

**Respuesta sintetizada:** TODO.

**Lo que aportó vs. lo que faltó:** TODO — qué comandos nos sirvieron tal cual, cuáles descartamos por no aplicar al modelo didáctico, y qué comandos del dominio tuvimos que agregar nosotros (ej. `ALERT`, `LOG`, `SHUTDOWN`).
