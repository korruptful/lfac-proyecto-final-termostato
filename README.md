# 🌡️ DSL Termostato — Proyecto Final LFAC 2026

**Lenguajes Formales, Autómatas y Compiladores** · Universidad Tecnológica de Panamá
Facultad de Ingeniería de Sistemas Computacionales · Grupo 1IL-143 · 2do Semestre 2026

Implementación de un **lexer + parser + AST + validador semántico + simulador** para un
Lenguaje Específico de Dominio (DSL) que controla un termostato / medidor de temperatura
automático, desarrollado íntegramente con **PLY (Python Lex-Yacc)**.

---

## 👥 Integrantes

| # | Nombre | Rol principal | Archivos |
|---|--------|---------------|----------|
| 1 | Jose Luis Silvera | Lexer y Tokens | `codigo/lexer.py` |
| 2 | *(por asignar)* | Gramática y Precedencia | `codigo/parser.py` (reglas) |
| 3 | *(por asignar)* | AST y Recorrido | `codigo/parser.py` (nodos) + `codigo/main.py` |
| 4 | *(por asignar)* | Validación Semántica | `codigo/semantica.py` |
| 5 | *(por asignar)* | Simulación, Pruebas y Bitácora/IA | `pruebas/`, `docs/bitacora_ddr.md` |

Ver [`ROLES.md`](./ROLES.md) para el detalle de cada rol y el workflow de GitHub.

---

## 🚀 Cómo ejecutar

### Requisitos
- Python 3.10 o superior
- PLY 3.11 (fijado en `requirements.txt`)

### Instalación
```bash
# Clonar el repo
git clone https://github.com/<usuario>/lfac-proyecto-final-termostato.git
cd lfac-proyecto-final-termostato

# Instalar dependencias
pip install -r requirements.txt
```

### Correr un programa `.dsl`
```bash
# Desde la carpeta codigo/
cd codigo
python main.py ../pruebas/validos/<nombre>.dsl

# O con el script bash
./run ../pruebas/validos/<nombre>.dsl
```

### Modo debug (muestra tokens + AST + validaciones)
```bash
python main.py ../pruebas/validos/<nombre>.dsl --debug
```

---

## 📋 Alcance del lenguaje (a definir por el equipo)

El DSL debe cumplir el mínimo que exige el PDF:

- **Al menos 8 comandos distintos** propios del dominio del termostato.
- **Declaración de variables** con `SET`.
- **Expresiones aritméticas** (`+ - * /`) con precedencia correcta.
- **Expresiones lógicas** (`== != > < AND OR`).
- **Comentarios** de una línea (`#` o `//`).
- **Estructuras de control:** `IF/THEN/ELSE/ENDIF`, `REPEAT/ENDREPEAT`, `BEGIN/END`.
- **Al menos 2 validaciones semánticas** propias del dominio.

La lista final de comandos, operadores y validaciones se acuerda entre los
5 integrantes y se documenta en `docs/anexos/anexo_C_plan.md`.

---

## 📁 Estructura del repositorio

```
lfac-proyecto-final-termostato/
├── README.md                        ← este archivo
├── ROLES.md                         ← reparto detallado + workflow GitHub
├── requirements.txt                 ← ply==3.11
├── .gitignore                       ← ignora __pycache__, parser.out, parsetab.py
├── codigo/
│   ├── lexer.py                     ← Integrante 1
│   ├── parser.py                    ← Integrantes 2 y 3
│   ├── semantica.py                 ← Integrante 4
│   ├── main.py                      ← Integrante 3 (punto de entrada)
│   ├── run                          ← script bash wrapper
│   └── README.md                    ← instrucciones específicas del código
├── pruebas/
│   ├── validos/                     ← 5 programas .dsl correctos (por hacer)
│   └── invalidos/                   ← 5 programas con errores (por hacer)
└── docs/
    ├── bitacora_ddr.md              ← Bitácora de Decisiones (mín. 6 entradas)
    ├── declaracion_ia.md            ← Declaración de uso de IA
    ├── reflexiones/                 ← 1 archivo por integrante
    └── anexos/                      ← Anexos A, B, C (y D si aplica)
```

---

## 🤖 Uso de IA

Este proyecto adopta el marco **ASPIRE** (Mengesha et al., 2026) para el uso de IA
generativa. **Toda interacción con IA se documenta** en `docs/bitacora_ddr.md`.
Ver `docs/declaracion_ia.md` para la declaración final firmada por el equipo.

**Semáforo del equipo:**
- 🟢 IA libre: casos de prueba, pulir mensajes de error, mejorar redacción.
- 🟡 IA con verificación: borradores de reglas `p_`, regex, sugerencias de precedencia.
- 🔴 Sin IA: diseño propio de la gramática, resolución de ambigüedades, validaciones del dominio.

---

## 📅 Cronograma interno

| Fecha | Hito |
|-------|------|
| Vie 4 dic | Setup repo + acuerdo de comandos y tokens + lexer inicial |
| Sáb 5 dic | Parser + AST + primeras validaciones semánticas |
| Dom 6 dic | Integración + 10 programas de prueba + simulación |
| Lun 7 dic | Bitácora final + reflexiones + video + entrega (23:59) |

---

## 📝 Licencia

Trabajo académico — Universidad Tecnológica de Panamá, 2026.
