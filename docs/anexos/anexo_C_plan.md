# Anexo C · Plan de diseño (Fase Plan)

**Proyecto Final LFAC 2026** · Grupo 1IL-143

> Este plan se entrega antes de programar y se revisa en clase de forma
> formativa (sin calificación) para detectar gramáticas inviables o
> alcances desproporcionados.

## 1. Sistema elegido

**Termostato / medidor de temperatura automático.**

TODO: justificar en un párrafo por qué este sistema cumple los
requisitos mínimos (≥8 comandos, control de flujo, estados observables).

## 2. Tabla preliminar de tokens

TODO: completar con lo que acuerde el equipo.

### Palabras reservadas
| Texto fuente | Qué representa |
|--------------|----------------|
| `...` | ... |

### Operadores
| Símbolo | Tipo | Precedencia |
|---------|------|-------------|
| `...` | ... | ... |

### Literales y otros
| Token | Patrón (regex) | Ejemplo |
|-------|----------------|---------|
| `NUMBER` | ... | ... |
| `STRING` | ... | ... |
| `ID` | ... | ... |

### Comentarios
TODO: indicar si se usan `#`, `//`, o ambos.

## 3. Gramática EBNF (borrador)

```ebnf
TODO: escribir la gramática en EBNF.

Ejemplo de la forma esperada (la gramática real la define el equipo):

programa       ::= sentencias
sentencias     ::= sentencia+
sentencia      ::= asignacion
                 | comando_dominio
                 | ...

asignacion     ::= 'SET' ID '=' expr ';'
...
```

## 4. Precedencia y asociatividad

TODO: listar de menor a mayor precedencia.

| Nivel | Asociatividad | Operadores |
|-------|---------------|------------|
| 1 (menor) | left | ... |
| ... | ... | ... |

## 5. Estrategia de uso de IA

(Ver semáforo en `declaracion_ia.md` y `anexo_A_assess.md`.)

TODO: anotar aquí cualquier ajuste específico al plan derivado de la Fase A.

## 6. Estructura de la bitácora

IDs correlativos (DDR-01, DDR-02, ...). Cada decisión se registra en el
momento, no al final. Responsable: Integrante 5 consolida, pero cualquier
integrante puede añadir entradas.

## 7. Reparto de trabajo y calendario (grupo de 4)

| Fecha | Quién | Qué |
|-------|-------|-----|
| Vie 4 dic PM | Integrante 1 | Lexer base + repo setup |
| Vie 4 dic PM | Integrante 4 | Esqueleto de `main.py` + primer programa `.dsl` |
| Sáb 5 dic AM | Integrante 2 | Clases del AST + reglas de la gramática + precedencia |
| Sáb 5 dic PM | Integrante 3 | Validaciones semánticas |
| Sáb 5 dic PM | Integrante 4 | 2 programas válidos más + abrir bitácora |
| Dom 6 dic AM | Integrante 3 | Simulador completo (Interprete + Termostato) |
| Dom 6 dic AM | Todos | Integración + fix de bugs |
| Dom 6 dic PM | Integrante 4 | Programas inválidos + bitácora final |
| Lun 7 dic AM | Todos | Informe + reflexiones individuales |
| Lun 7 dic PM | Todos | Video + revisión final + entrega |
