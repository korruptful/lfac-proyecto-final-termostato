# 👥 Reparto de roles — DSL Termostato (LFAC 2026)

Somos **4 integrantes**. El PDF propone 6 roles originales; aquí los
consolidamos en 4 — cada integrante cubre más de un archivo, pero el
trabajo queda balanceado.

> El rol de **Bitácora e IA** lo asume quien mejor domina el proyecto
> completo (Integrante 4), combinado con pruebas y el wiring del `main.py`.

---

## 🧰 Reglas de GitHub para TODOS (léelas antes de empezar)

1. 🌿 **Trabajamos todos en `main`** — nada de branches, son 3 días.
2. 🔄 **`git pull` ANTES de empezar a trabajar** y **ANTES de hacer push**.
3. 💾 **Commits pequeños y seguidos** después de cada avance funcional. Mensajes claros:
   - `"lexer: agregados tokens de comandos HEATER/COOLER"`
   - `"parser: resuelto conflicto shift/reduce en IF/ELSE con %nonassoc"`
   - `"semantica: validación de temperatura fuera de rango"`
4. 📵 **NUNCA** commitear `parser.out`, `parsetab.py` ni `__pycache__/` — ya están en `.gitignore`.
5. 🗣️ **Si dos personas van a tocar el mismo archivo** (Integrantes 3 y 4 en `main.py`), avisar en el grupo de WhatsApp primero.
6. 🛑 **Si algo se rompe en `main`**, avisen de inmediato; cualquiera puede revertir con `git revert <hash>`.
7. 📦 **Antes de entregar el .zip final**, borrar la carpeta `.git/` del zip. El profe quiere el código, no el historial.

**Herramienta recomendada para quien no sepa Git por terminal:** [GitHub Desktop](https://desktop.github.com/) — interfaz gráfica, se aprende en 15 min.

---

## 🔤 Integrante 1 — Lexer y Tokens ⭐ (Jose Luis Silvera)

**Archivos propios:** `codigo/lexer.py`
**Archivos que lee pero no modifica:** ninguno

### Qué hace
- 📝 Define los tokens del DSL del termostato.
- 🔍 Escribe las expresiones regulares.
- 🚨 Pone las palabras reservadas en diccionario (para evitar el bug de que `SET` se detecte como `ID`).
- 💬 Maneja comentarios (`#` y/o `//`).
- ❌ Implementa `t_error` con mensaje de línea y columna + `t.lexer.skip(1)`.
- 📏 Función `columna()` para localizar errores.

### GitHub workflow
- 🎯 **Primer commit del proyecto** — el lexer debe estar antes de que el parser arranque.
- 📤 Commit cuando termines cada bloque (tokens → regex → errores → prueba).
- 📢 **Avisa al Integrante 2** apenas tengas la lista de tokens congelada — él/ella la importa en `parser.py`.
- 🏷️ Commit sugerido: `"lexer: versión inicial con N comandos del termostato + comentarios"`

### En la defensa responde
- Por qué el orden de palabras reservadas
- Cómo se detectan errores léxicos
- Qué regex fue la más complicada y por qué

### Pregunta guía asignada
*"¿Qué prompts funcionaron y cuáles no?"*

---

## 📐🌳 Integrante 2 — Parser + AST (Abdullah Patel)

**Archivos propios:** `codigo/parser.py` (completo: reglas, precedencia, nodos del AST, impresor)
**Archivos que lee:** `codigo/lexer.py` (para importar `tokens`)

### Qué hace
**Parte Gramática:**
- 📜 Diseña la gramática EBNF del lenguaje.
- ⚙️ Escribe las reglas `p_` en PLY.
- 🎚️ Declara precedencia con `%left`, `%right`, `%nonassoc`.
- ⚔️ Resuelve conflictos shift/reduce y reduce/reduce.
- 🛟 Implementa `p_error` con recuperación básica.

**Parte AST:**
- 🎨 Diseña las clases de nodos (`Asignar`, `Si`, `Repetir`, `BinOp`, etc.) — una por cada construcción de la gramática.
- 📍 Cada nodo guarda al menos la línea para mensajes de error.
- 🔗 En cada regla `p_`, devuelve un nodo (`p[0] = Nodo(...)`), nunca tokens crudos.
- 🖨️ Escribe el impresor indentado del AST para `--debug`.
- ⭐ Bonus: exportar AST a Graphviz.

### GitHub workflow
- ⏸️ **Espera** a que Integrante 1 confirme la lista de tokens antes de empezar fuerte (puedes ir pensando la gramática en papel mientras).
- 📤 Commit por bloques: clases de nodos → precedencia → reglas de expresiones → reglas de sentencias → impresor del AST.
- 📢 **Avisa al Integrante 3** cuando las clases del AST estén listas — él/ella las importa en `semantica.py`.
- 🏷️ Commits sugeridos:
  - `"ast: clases base de nodos (Programa, Asignar, Si, Repetir, BinOp)"`
  - `"parser: reglas de expresiones aritméticas y relacionales"`
  - `"parser: resuelto conflicto dangling-else con regla ELSE explícita"`
  - `"parser: recuperación de errores con parser.errok()"`
  - `"ast: impresor indentado para flag --debug"`

### En la defensa responde
- Por qué cada tipo de nodo existe y qué guarda
- Cómo se resolvió cada conflicto de PLY
- Por qué esa precedencia
- Por qué dos pasadas separadas (semántica + simulación)

### Pregunta guía asignada
*"¿Qué decisión de diseño tomarías distinto hoy?"*

---

## 🧠🌡️ Integrante 3 — Semántica + Simulación (Jorge Chen)

**Archivos propios:**
- `codigo/semantica.py` (completo)
- Clases `Interprete` y `Termostato` dentro de `codigo/main.py`

**Archivos que lee:** `codigo/parser.py` (importa las clases de nodos)

### Qué hace
**Parte Semántica:**
- ✅ Implementa **al menos 2 validaciones semánticas** propias del dominio del termostato. Ideas que el equipo puede considerar:
  - Uso de variables no declaradas
  - Rango físico de temperatura
  - Comparación entre tipos incompatibles (string vs número)
  - `REPEAT` con número negativo o no entero
  - `WAIT` con tiempo negativo
  - Argumentos obligatorios faltantes
- 🗂️ Mantiene una tabla de símbolos.
- 📍 Errores con línea.
- 🔁 Acumula errores (no se cae al primero).

**Parte Simulación:**
- 🌡️ Programa el estado del termostato (clase `Termostato`) y el intérprete (clase `Interprete`).
- ✨ Ejecuta cada tipo de nodo del AST (comandos, IF, REPEAT, bloques, expresiones).
- 📺 Muestra la simulación con texto claro: calentador on/off, temperatura, alertas, logs.
- 🧮 Evalúa expresiones aritméticas, lógicas y relacionales.

### GitHub workflow
- ⏸️ **Espera** a que Integrante 2 tenga las clases de nodos del AST listas antes de empezar (al menos las firmas).
- 🤝 **Coordinas con Integrante 4** en `main.py`: tú metes `Interprete` y `Termostato`; él/ella arma el pipeline (abrir archivo, llamar lexer→parser→semántica→simulación).
- 📤 Commit por cada validación nueva y por cada tipo de nodo del simulador.
- 🏷️ Commits sugeridos:
  - `"semantica: tabla de símbolos + validación de variable no declarada"`
  - `"semantica: validación de rango físico para SET_TEMP"`
  - `"main: clase Termostato con estados calentador/enfriador"`
  - `"main: Interprete evalúa expresiones y ejecuta control de flujo"`

### En la defensa responde
- Por qué esas validaciones y no otras
- Cómo la tabla de símbolos conecta con el AST
- Casos límite probados
- Cómo se ejecuta el AST (dispatcher visitor, evaluación de expresiones)

### Pregunta guía asignada
*"¿Qué aprendiste que no habrías aprendido si la IA lo hacía todo?"*

---

## 🧪📓 Integrante 4 — Pruebas + Bitácora/IA + Wiring (Edward Liu) ⭐

**Archivos propios:**
- `pruebas/validos/*.dsl` (5 programas)
- `pruebas/invalidos/*.dsl` (5 programas)
- `docs/bitacora_ddr.md`
- `docs/declaracion_ia.md`
- Función `main()` y el pipeline de `codigo/main.py` (imports, argumento `--debug`, encadenar fases)

**Archivos que lee:** TODO el código, para poder documentarlo y probarlo

### Qué hace
**Parte Wiring (main.py):**
- 🔌 Importa lo que hace falta de `lexer`, `parser` y `semantica`.
- 🧭 Parsea argumentos de línea (`archivo.dsl`, `--debug`).
- 📂 Lee el archivo, maneja `FileNotFoundError`.
- 🔗 Encadena las fases: léxico → sintáctico → semántico → simulación.
- 🚨 Si hay errores en cualquier fase, los muestra y hace `sys.exit(1)` (NO simula).

**Parte Pruebas:**
- ✍️ Escribe los **10 programas de prueba** en `.dsl`:
  - **5 válidos** que cubran expresiones, bloques, `REPEAT`, condicionales, comentarios.
  - **5 inválidos**: mínimo 1 léxico, 1 sintáctico y 1 semántico (los otros 2 a elección).
- 🧪 Corre cada prueba y verifica que el mensaje de error salga como se espera.

**Parte Bitácora/IA:**
- 📓 Lleva la **Bitácora de Decisiones (DDR)** — mínimo 6 entradas con: decisión, alternativas, prompt usado, criterio propio, verificación y revisión honesta ("¿la IA acertó?").
- 💎 **Incluye mínimo 2 entradas donde la IA se equivocó** — el PDF dice que valen más que 20 prompts exitosos.
- 🤖 Redacta la **declaración de uso de IA** final (`docs/declaracion_ia.md`).

### GitHub workflow
- 🚀 **Puedes empezar en paralelo**: el pipeline de `main.py` y los `.dsl` son texto; no dependes 100% del resto.
- 📓 **Lleva la bitácora en vivo**: cada vez que otro integrante hace un commit importante, agregas una entrada al DDR.
- 📤 Commit frecuente en `docs/` y `pruebas/`.
- 🏷️ Commits sugeridos:
  - `"main: pipeline lexer→parser→semantica→simulación"`
  - `"pruebas: 5 programas válidos cubriendo todas las estructuras"`
  - `"pruebas: programas inválidos para errores léxicos/sintácticos/semánticos"`
  - `"docs: DDR-04 conflicto shift/reduce IF/ELSE"`

### En la defensa responde
- Los 10 programas, qué demuestra cada uno
- Cómo se recupera el analizador de errores
- La bitácora: por qué cada decisión
- El uso de IA del grupo

### Pregunta guía asignada
*"¿En qué momento la IA se equivocó y cómo lo detectaste?"*

---

## 🤖 Uso de IA — lo que TODOS deben tener claro

### ✅ Permitido (con registro en bitácora)
- Explorar alternativas de gramática
- Entender conflictos shift/reduce de PLY
- Generar borradores de código que luego comprenden, modifican y prueban
- Proponer casos de prueba
- Pulir redacción del informe y mensajes de error

### ❌ Prohibido
- Entregar código que ningún integrante pueda explicar (**regla de oro**)
- Usar otra librería que no sea PLY (nada de ANTLR, Lark, SLY, pyparsing)
- Usar IA para redactar las reflexiones individuales
- Ocultar el uso de IA o inventar registros

### 💎 La regla de oro del PDF
> "Incluir al menos 2 entradas donde la IA se equivocó vale más que 20 prompts exitosos."

Cuando la IA les falle, **guárdenlo** y pónganlo en el DDR como entrada separada.

---

## 📅 Calendario del equipo (4 integrantes)

| Fecha | Quién | Qué | Commit esperado |
|-------|-------|-----|-----------------|
| Vie 4 dic PM | Integrante 1 | Lexer base | `"lexer: versión inicial con tokens y errores"` |
| Vie 4 dic PM | Integrante 4 | Esqueleto de `main.py` + primer programa `.dsl` | `"main: pipeline esqueleto"` + `"pruebas: 01_basico.dsl"` |
| Sáb 5 dic AM | Integrante 2 | Clases AST + reglas gramaticales | `"parser: gramática + nodos AST"` |
| Sáb 5 dic PM | Integrante 3 | Validaciones semánticas | `"semantica: 2+ validaciones del dominio"` |
| Sáb 5 dic PM | Integrante 4 | 2 programas válidos más + abrir bitácora | `"pruebas: más programas"` + `"docs: primeras entradas DDR"` |
| Dom 6 dic AM | Integrante 3 | Simulador completo | `"main: Interprete + Termostato"` |
| Dom 6 dic AM | Todos | Integración + fix de bugs | varios |
| Dom 6 dic PM | Integrante 4 | 5 inválidos + bitácora final | `"docs: bitácora completa (6+ entradas)"` |
| Lun 7 dic AM | Todos | Informe + reflexiones individuales | `"docs: informe técnico"` |
| Lun 7 dic PM | Todos | Video + entrega (23:59) | `"release: entrega final"` |

---

## 🎤 Defensa oral — reparto fijo

Cada integrante defiende SU parte, pero también responde **UNA pregunta cruzada** elegida por el profe. **Todos deben saber lo que hacen los demás, al menos a alto nivel.**

El domingo 6 dic PM hacemos una **pre-defensa interna** de 20 min donde cada quien le explica a los demás su parte. Si alguien no puede explicarla, ahí lo detectamos antes de la defensa real.
