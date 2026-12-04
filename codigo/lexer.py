# ═══════════════════════════════════════════════════════════════════
#  lexer.py — Analizador léxico del DSL del Termostato
#  Proyecto Final LFAC 2026 — Grupo 1IL-143
#  Rol: Integrante 1 — Lexer y Tokens
# ═══════════════════════════════════════════════════════════════════
#
# Tareas pendientes de este archivo:
#   1. Definir el diccionario de palabras reservadas
#   2. Definir la lista `tokens` que PLY necesita
#   3. Escribir las reglas de los tokens (regex y funciones)
#   4. Manejar comentarios y saltos de línea
#   5. Implementar t_error con línea, columna y recuperación
#   6. Construir el objeto `lexer`
#
# Recuerda:
#   - Las palabras reservadas van en un DICCIONARIO para que t_ID las
#     reconozca. Si no, "SET" se detecta como ID y la gramática falla.
#   - t_error DEBE llamar a t.lexer.skip(1) o entra en loop infinito.
#   - Los saltos de línea se cuentan en una función aparte (t_newline).
# ═══════════════════════════════════════════════════════════════════

import ply.lex as lex


# ───────────────────────────────────────────────────────────────────
# 1. PALABRAS RESERVADAS
# ───────────────────────────────────────────────────────────────────
# TODO: llenar con las palabras reservadas acordadas por el equipo
# Formato:  'TEXTO_EN_FUENTE': 'NOMBRE_DEL_TOKEN'
reservadas = {
    # 'SET': 'SET',
    # ...
}


# ───────────────────────────────────────────────────────────────────
# 2. LISTA DE TOKENS
# ───────────────────────────────────────────────────────────────────
# TODO: agregar los tokens del DSL
tokens = [
    # Literales:    'NUMBER', 'STRING', 'ID', ...
    # Aritméticos:  'PLUS', 'MINUS', ...
    # Relacionales: 'EQ', 'NEQ', ...
    # Delimitadores:'SEMICOLON', 'LPAREN', ...
] + list(set(reservadas.values()))


# ───────────────────────────────────────────────────────────────────
# 3. REGLAS SIMPLES (regex en strings)
# ───────────────────────────────────────────────────────────────────
# TODO: ejemplo →  t_PLUS = r'\+'
#
# Importante: los operadores de 2 caracteres (== != >= <=) deben
# definirse antes de los de 1 caracter (> < =).


# ───────────────────────────────────────────────────────────────────
# 4. CARACTERES A IGNORAR
# ───────────────────────────────────────────────────────────────────
t_ignore = ' \t'


# ───────────────────────────────────────────────────────────────────
# 5. REGLAS CON FUNCIÓN (el orden SÍ importa)
# ───────────────────────────────────────────────────────────────────

# TODO: comentarios de una línea (# y/o //)
# def t_COMENTARIO(t):
#     r'...'
#     pass  # Se descarta

# TODO: cadenas entre comillas
# def t_STRING(t):
#     r'...'
#     return t

# TODO: números (enteros y decimales)
# def t_NUMBER(t):
#     r'...'
#     return t

# TODO: identificador — CRÍTICO: consultar diccionario de reservadas
# def t_ID(t):
#     r'[A-Za-z_][A-Za-z0-9_]*'
#     t.type = reservadas.get(t.value, 'ID')
#     return t

# TODO: contar saltos de línea
# def t_newline(t):
#     r'\n+'
#     t.lexer.lineno += len(t.value)


# ───────────────────────────────────────────────────────────────────
# 6. CÁLCULO DE COLUMNA (para mensajes de error)
# ───────────────────────────────────────────────────────────────────
def columna(input_text, token):
    """Devuelve la columna (1-indexed) de un token dentro de su línea."""
    linea_inicio = input_text.rfind('\n', 0, token.lexpos) + 1
    return (token.lexpos - linea_inicio) + 1


# ───────────────────────────────────────────────────────────────────
# 7. MANEJO DE ERRORES LÉXICOS
# ───────────────────────────────────────────────────────────────────
errores_lexicos = []  # Buffer consultable desde main.py


def t_error(t):
    # TODO: calcular columna, formatear mensaje, guardar en errores_lexicos,
    #       imprimir, y finalmente llamar t.lexer.skip(1)
    pass


# ───────────────────────────────────────────────────────────────────
# 8. CONSTRUIR EL LEXER
# ───────────────────────────────────────────────────────────────────
# TODO: descomentar cuando haya reglas de tokens definidas
# lexer = lex.lex()


# ───────────────────────────────────────────────────────────────────
# 9. MODO PRUEBA DIRECTO:  python lexer.py archivo.dsl
# ───────────────────────────────────────────────────────────────────
if __name__ == '__main__':
    import sys

    if len(sys.argv) < 2:
        print("Uso: python lexer.py <archivo.dsl>")
        sys.exit(1)

    # TODO: abrir el archivo, pasar su contenido a lexer.input(),
    #       iterar sobre lexer para imprimir tokens
    print("TODO: implementar modo prueba del lexer")
