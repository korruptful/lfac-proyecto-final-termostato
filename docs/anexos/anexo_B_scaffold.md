# Anexo B · Taller de calibración (Fase Scaffold)

**Proyecto Final LFAC 2026** · Grupo 1IL-143

## Ejercicio 1 — Caza de errores en un lexer PLY

**Prompt enviado:** <...>

**Lexer devuelto por la IA (resumen):** <...>

**Defectos encontrados:**
1. <ej. `t_ID` declarado antes de las palabras reservadas → éstas son tratadas como ID>
2. <ej. `t_error` sin `t.lexer.skip(1)` → loop infinito>
3. <...>

**Cómo lo corregimos:** <...>

**Cómo lo comprobamos:** <...>

---

## Ejercicio 2 — El else colgante

**Prompt enviado:** <...>

**Gramática devuelta:** <...>

**Conflicto reportado por PLY (texto real):** <pegar la salida>

**Solución adoptada:** <ej. `%nonassoc THEN` + `%nonassoc ELSE` o reescritura de la regla>

**Explicación propia:** <...>

---

## Ejercicio 3 — Auditoría de una respuesta "segura"

**Prompt enviado:** <ej. "Dame una validación semántica que impida temperaturas inválidas">

**Propuesta de la IA:** <...>

**Contraejemplo que la rompe:** <ej. `SET_TEMP -273` no se detectaba>

**Corrección aplicada:** <...>
