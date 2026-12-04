# 👥 Reparto de roles — DSL Termostato (LFAC 2026)

Como son **5 integrantes** y el PDF propone 6 roles originales, uno lleva **doble rol**:
su parte técnica + la **Bitácora e IA** (que es el 20% de la nota).

Este documento es la referencia que cada integrante consulta cuando tiene dudas
sobre qué le toca y cómo se coordina con los demás por GitHub.

---

## 🧰 Reglas de GitHub para TODOS (léelas antes de empezar)

1. 🌿 **Trabajamos todos en `main`** — nada de branches, son 3 días.
2. 🔄 **`git pull` ANTES de empezar a trabajar** y **ANTES de hacer push**.
3. 💾 **Commits pequeños y seguidos** después de cada avance funcional. Mensajes claros:
   - `"lexer: agregados tokens de comandos HEATER/COOLER"`
   - `"parser: resuelto conflicto shift/reduce en IF/ELSE con %nonassoc"`
   - `"semantica: validación de temperatura fuera de rango"`
4. 📵 **NUNCA** commitear `parser.out`, `parsetab.py` ni `__pycache__/` — ya están en `.gitignore`.
5. 🗣️ **Si dos personas van a tocar el mismo archivo** (Integrantes 2 y 3 en `parser.py`), avisar en el grupo de WhatsApp primero.
6. 🛑 **Si algo se rompe en `main`**, avisen de inmediato; cualquiera puede revertir con `git revert <hash>`.
7. 📦 **Antes de entregar el .zip final**, borrar la carpeta `.git/` del zip. El profe quiere el código, no el historial.

**Herramienta recomendada para quien no sepa Git por terminal:** [GitHub Desktop](https://desktop.github.com/) — interfaz gráfica, se aprende en 15 min.

---

## 🔤 Integrante 1 — Lexer y Tokens ⭐ (Korruptful)

**Archivos propios:** `codigo/lexer.py`
**Archivos que lee pero no modifica:** ninguno

### Qué hace
- 📝 Define los tokens del DSL del termostato.
- 🔍 Escribe las expresiones regulares.
- 🚨 Pone las palabras reservadas en diccionario (para evitar el bug de que `SET` se detecte como `ID`).
- 💬 Maneja comentarios (`#` y `//`).
- ❌ Implementa `t_error` con mensaje de línea y columna + `t.lexer.skip(1)`.

### GitHub workflow
- 🎯 **Primer commit del repo** después del setup inicial.
- 📤 Commit cuando termines cada bloque (tokens → regex → errores → prueba).
- 📢 **Avisa al Integrante 2** apenas tengas la lista de tokens congelada — él/ella la importa en `parser.py`.
- 🏷️ Commit sugerido: `"lexer: versión inicial con 10 comandos del termostato + comentarios"`

### En la defensa responde
- Por qué el orden de palabras reservadas
- Cómo se detectan errores léxicos
- Qué regex fue la más complicada y por qué

### Pregunta guía asignada
*"¿Qué prompts funcionaron y cuáles no?"*

---

## 📐 Integrante 2 — Gramática y Precedencia

**Archivos propios:** `codigo/parser.py` (sección de **reglas** `p_`, precedencia, `p_error`)
**Archivos que lee:** `codigo/lexer.py` (para importar `tokens`)

### Qué hace
- 📜 Diseña la gramática EBNF del lenguaje.
- ⚙️ Escribe las reglas `p_` en PLY.
- 🎚️ Declara precedencia con `%left`, `%right`, `%nonassoc`.
- ⚔️ Resuelve conflictos shift/reduce y reduce/reduce.
- 🛟 Implementa recuperación de errores.

### GitHub workflow
- ⏸️ **Espera** a que Integrante 1 confirme la lista de tokens antes de empezar fuerte (puedes ir pensando la gramática en papel mientras).
- 🤝 **Coordina con Integrante 3**: tú escribes reglas → Integrante 3 agrega los `p[0] = NodoXXX(...)` de cada regla. Lo mejor: haces todas las reglas con `pass`, Integrante 3 va llenando los nodos encima.
- 📤 Commit después de cada bloque (expresiones → sentencias → control de flujo → precedencia).
- 🏷️ Commits sugeridos:
  - `"parser: reglas de expresiones aritméticas y relacionales"`
  - `"parser: resuelto conflicto dangling-else con regla ELSE explícita"`
  - `"parser: recuperación de errores con parser.errok()"`

### En la defensa responde
- Por qué cada regla está así
- Cómo se resolvió cada conflicto de PLY
- Por qué esa precedencia

### Pregunta guía asignada
*"¿Qué decisión de diseño tomarías distinto hoy?"*

---

## 🌳 Integrante 3 — AST y Recorrido

**Archivos propios:**
- `codigo/parser.py` (sección de **clases de nodos** y acciones `p[0] = ...`)
- `codigo/main.py` (impresor del AST y wiring general)

**Archivos que lee:** `codigo/lexer.py`, `codigo/semantica.py`

### Qué hace
- 🎨 Diseña las clases de nodos (`Asignar`, `Si`, `Repetir`, `BinOp`, etc.).
- 📍 Cada nodo guarda al menos la línea.
- 🔗 Trabaja con Integrante 2 para que cada regla `p_` devuelva un nodo.
- 🖨️ Escribe el impresor indentado para `--debug`.
- ⭐ Bonus: exportar AST a Graphviz.

### GitHub workflow
- 🤝 **Trabajas en el mismo archivo que Integrante 2** (`parser.py`). Dividan así:
  - Integrante 2 toca la parte de abajo (reglas `p_` y precedencia).
  - Tú tocas la parte de arriba (clases de nodos) y la asignación `p[0] = Nodo(...)` dentro de cada regla.
  - **Coordinen**: hagan `git pull` cada 15-20 min cuando trabajen al mismo tiempo.
- 📤 Commit después de: clases de nodos → impresor del AST → `main.py` wiring.
- 🏷️ Commits sugeridos:
  - `"ast: clases base de nodos (Programa, Asignar, Si, Repetir, BinOp)"`
  - `"ast: impresor indentado para flag --debug"`
  - `"main: wiring lexer+parser+semántica+simulador"`

### En la defensa responde
- Por qué cada tipo de nodo existe
- Por qué dos pasadas separadas (semántica + simulación)
- Qué guarda cada nodo

### Pregunta guía asignada
*"¿Qué aprendiste que no habrías aprendido si la IA lo hacía todo?"*

---

## 🧠 Integrante 4 — Validación Semántica

**Archivos propios:** `codigo/semantica.py`
**Archivos que lee:** `codigo/parser.py` (importa las clases de nodos)

### Qué hace
- ✅ Implementa **al menos 2 validaciones semánticas** propias del dominio del termostato (el PDF exige 2). Ideas que el equipo puede considerar:
  - Uso de variables no declaradas
  - Rango físico de temperatura
  - Comparación entre tipos incompatibles (string vs número)
  - `REPEAT` con número negativo o no entero
  - `WAIT` con tiempo negativo
  - Argumentos obligatorios faltantes
- 🗂️ Mantiene una tabla de símbolos.
- 📍 Errores con línea.
- 🔁 Acumula errores (no se cae al primero).

### GitHub workflow
- ⏸️ **Espera** a que Integrante 3 tenga las clases de nodos listas (o al menos definidas) antes de empezar.
- 📤 Commit por cada validación nueva.
- 🏷️ Commits sugeridos:
  - `"semantica: tabla de símbolos + validación de variable no declarada"`
  - `"semantica: validación de rango físico para SET_TEMP"`
  - `"semantica: validación de tipos incompatibles en comparaciones"`

### En la defensa responde
- Por qué esas validaciones y no otras
- Cómo la tabla de símbolos conecta con el AST
- Casos límite probados

### Pregunta guía asignada
*"¿En qué momento la IA se equivocó y cómo lo detectaste?"*

---

## 🧪 Integrante 5 — Simulación, Pruebas y Bitácora/IA ⭐ (doble rol)

**Archivos propios:**
- `pruebas/validos/*.dsl` (5 programas)
- `pruebas/invalidos/*.dsl` (5 programas)
- `docs/bitacora_ddr.md`
- `docs/declaracion_ia.md`
- Simulador dentro de `codigo/main.py` (clase `Interprete` y `Termostato`)

**Archivos que lee:** TODO el código, para poder documentarlo

### Qué hace
- 🌡️ Programa la simulación del termostato (estados, respuesta a comandos).
- ✍️ Escribe 10 programas de prueba (5 válidos + 5 inválidos).
- 📓 Lleva la Bitácora de Decisiones (DDR) con mínimo 6 entradas.
- 🤖 Redacta la declaración de uso de IA final.

### GitHub workflow
- 🚀 **Puedes empezar en paralelo**: los programas `.dsl` son texto plano; no necesitas esperar a nadie.
- 📓 **Lleva la bitácora en vivo**: cada vez que otro integrante hace un commit importante, agregas una entrada al DDR.
- 📤 Commit frecuente en `docs/` y `pruebas/`.
- 🏷️ Commits sugeridos:
  - `"pruebas: 5 programas válidos cubriendo todas las estructuras"`
  - `"pruebas: programas inválidos para errores léxicos/sintácticos/semánticos"`
  - `"docs: DDR-04 conflicto shift/reduce IF/ELSE"`
  - `"main: simulador del termostato con estados de calentador/enfriador"`

### En la defensa responde
- Los 10 programas, la simulación, la recuperación de errores
- La bitácora: por qué cada decisión
- El uso de IA del grupo

### Pregunta guía asignada
*"¿Qué sugerencia de la IA cambiaste o rechazaste, y por qué?"*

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

## 📅 Calendario del equipo

| Fecha | Quién | Qué | Commit esperado |
|-------|-------|-----|-----------------|
| Vie 4 dic PM | Integrante 1 | Lexer base + repo setup | `"setup: estructura del repo"` + `"lexer: versión inicial"` |
| Sáb 5 dic AM | Integrante 2 | Reglas gramaticales | `"parser: gramática completa"` |
| Sáb 5 dic AM | Integrante 3 | Clases AST + impresor | `"ast: nodos + impresor --debug"` |
| Sáb 5 dic PM | Integrante 4 | Validaciones semánticas | `"semantica: 4 validaciones"` |
| Sáb 5 dic PM | Integrante 5 | 3 programas válidos + abrir bitácora | `"pruebas: primeros programas"` |
| Dom 6 dic AM | Todos | Integración + fix de bugs | varios |
| Dom 6 dic PM | Integrante 5 | 5 inválidos + simulación + bitácora | `"docs: bitácora final"` |
| Lun 7 dic AM | Todos | Informe + reflexiones individuales | `"docs: informe técnico"` |
| Lun 7 dic PM | Todos | Video + entrega (23:59) | `"release: entrega final"` |

---

## 🎤 Defensa oral — reparto fijo

Cada integrante defiende SU parte, pero también responde **UNA pregunta cruzada** elegida por el profe. **Todos deben saber lo que hacen los demás, al menos a alto nivel.**

El viernes 6 dic PM hacemos una **pre-defensa interna** de 20 min donde cada quien le explica a los demás su parte. Si alguien no puede explicarla, ahí lo detectamos antes de la defensa real.
