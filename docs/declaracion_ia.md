# 🤖 Declaración de Uso de IA

**Proyecto Final LFAC 2026** · Grupo 1IL-143 · DSL Termostato

---

## 1. Resumen del uso de IA en el proyecto

| Campo | Contenido |
|-------|-----------|
| **Herramientas y versión** | ChatGPT (GPT-4o / GPT-5), Claude (Sonnet 4.5 / Opus 4.7) |
| **Partes del trabajo asistidas** | Lexer (regex y manejo de errores), parser (precedencia y reglas `p_`), semántica (validaciones del dominio), simulador (patrón visitor), programas de prueba, mensajes de error, redacción del informe y de la bitácora |
| **Nivel de uso** | Uso amplio con registro (nivel 4 de la escala AIAS) |
| **Prompts clave (IDs en la bitácora)** | DDR-01 (elección del sistema), DDR-02 a DDR-05 (decisiones del lexer), DDR-06 a DDR-07 (precedencia y else colgante), DDR-08 (validaciones semánticas), DDR-09 (diseño del AST), DDR-10 (wiring del pipeline), DDR-11 (estrategia de pruebas), DDR-IA-01 y DDR-IA-02 (fallas detectadas en el lexer), DDR-IA-03 (falla detectada en la validación semántica de rango) |
| **Verificación** | Ejecución del pipeline completo con la bandera `--debug` sobre los 10 programas de prueba, comparación de las propuestas con la documentación oficial de PLY 3.11, auditoría de código generado mediante contraejemplos documentados en el Anexo B, e inspección manual del archivo `parser.out` cuando PLY reportó conflictos |

---

## 2. Semáforo de uso acordado por el equipo

- 🟢 **Verde (IA libre):** generar casos de prueba, pulir mensajes de error, revisar redacción del informe y de la bitácora, explicar conceptos de PLY ya cubiertos en clase.
- 🟡 **Amarillo (IA con verificación):** borradores de reglas `p_`, regex de tokens, sugerencias de precedencia y asociatividad, estructura del patrón visitor para el simulador.
- 🔴 **Rojo (sin IA):** diseño propio de la gramática del termostato, resolución de ambigüedades (como el else colgante), validaciones semánticas del dominio, redacción de las reflexiones individuales.

---

## 3. Acuerdos éticos del grupo

- Declaramos siempre el uso de IA en la bitácora de decisiones (DDR) y en esta declaración.
- No incorporamos código de otros equipos ni de repositorios públicos sin citar la fuente.
- Las reflexiones individuales se redactan de forma personal, sin IA.
- No aceptamos ninguna sugerencia de la IA que algún integrante no pueda explicar en la defensa oral.
- Toda falla detectada en una respuesta de IA se documenta como entrada DDR-IA en la bitácora, con prueba, análisis y corrección aplicada.

---

## 4. Integrantes y firmas

| # | Nombre | Cédula | Firma |
|---|--------|--------|-------|
| 1 | Jose Luis Silvera | 8-1013-1016 | _______________________ |
| 2 | Abdullah Patel | 8-1045-1192 | _______________________ |
| 3 | Jorge Chen | 8-998-649 | _______________________ |
| 4 | Edward Liu | 8-1018-2161 | _______________________ |

---

**Fecha:** 7 de diciembre de 2026

**Panamá, Universidad Tecnológica de Panamá — Facultad de Ingeniería de Sistemas Computacionales**
