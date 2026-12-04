# 🔧 Código fuente — DSL Termostato

## Archivos

| Archivo | Responsable | Descripción |
|---------|-------------|-------------|
| `lexer.py` | Integrante 1 | Analizador léxico (tokens, regex, errores léxicos) |
| `parser.py` | Integrantes 2 y 3 | Reglas de la gramática + clases de nodos del AST |
| `semantica.py` | Integrante 4 | Validación semántica sobre el AST |
| `main.py` | Integrantes 3 y 5 | Punto de entrada + Intérprete/Simulador |
| `run` | — | Script bash wrapper |

Todos los archivos están en estado **esqueleto con TODOs** — cada
integrante debe implementar su parte. Consulta `ROLES.md` en la raíz
para el detalle de cada rol.

## Uso (cuando esté implementado)

```bash
# Ejecutar un programa .dsl
python3 main.py ../pruebas/validos/<nombre>.dsl

# Ver tokens + AST + validaciones
python3 main.py ../pruebas/validos/<nombre>.dsl --debug

# Solo lexer
python3 lexer.py ../pruebas/validos/<nombre>.dsl

# Solo parser (muestra el AST)
python3 parser.py ../pruebas/validos/<nombre>.dsl

# Solo semántica
python3 semantica.py ../pruebas/validos/<nombre>.dsl
```

## Instalación de PLY

```bash
pip install ply==3.11
```

**Importante:** PLY 3.11 fue congelado en diciembre de 2025. La versión
se fija en `../requirements.txt` para evitar que una actualización del
repositorio de paquetes rompa el analizador.

## Archivos generados automáticamente por PLY

Al correr el parser por primera vez, PLY crea:
- `parser.out` → Tabla LALR generada (útil para depurar conflictos)
- `parsetab.py` → Caché de la tabla

Ambos están en `.gitignore`.
