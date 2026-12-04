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
    # ───── Estructura de control ─────
    'IF': 'IF',
    'THEN': 'THEN',
    'ELSE': 'ELSE',
    'ENDIF': 'ENDIF',
    'REPEAT': 'REPEAT',
    'TIMES': 'TIMES',
    'ENDREPEAT': 'ENDREPEAT',
    'BEGIN': 'BEGIN',
    'END': 'END',

    # ───── Operadores lógicos y booleanos ─────
    'AND': 'AND',
    'OR': 'OR',
    'NOT': 'NOT',
    'TRUE': 'TRUE',
    'FALSE': 'FALSE',

    # ───── Comandos del dominio (termostato) ─────
    'SET': 'SET',
    'SET_TEMP': 'SET_TEMP',
    'SET_THRESHOLD': 'SET_THRESHOLD',
    'HEATER_ON': 'HEATER_ON',
    'HEATER_OFF': 'HEATER_OFF',
    'COOLER_ON': 'COOLER_ON',
    'COOLER_OFF': 'COOLER_OFF',
    'READ_TEMP': 'READ_TEMP',
    'WAIT': 'WAIT',
    'ALERT': 'ALERT',
    'LOG': 'LOG',
    'SHUTDOWN': 'SHUTDOWN',
}


# ───────────────────────────────────────────────────────────────────
# 2. LISTA DE TOKENS
# ───────────────────────────────────────────────────────────────────
# TODO: agregar los tokens del DSL
tokens = [
    # Literales
    'NUMBER', 'STRING', 'ID',

    # Operadores aritméticos
    'PLUS', 'MINUS', 'TIMES_OP', 'DIVIDE',

    # Operadores relacionales
    'EQ', 'NEQ', 'GT', 'LT', 'GTE', 'LTE',

    # Asignación
    'ASSIGN',

    # Delimitadores
    'SEMICOLON', 'LPAREN', 'RPAREN',
] + list(set(reservadas.values()))


# ───────────────────────────────────────────────────────────────────
# 3. REGLAS SIMPLES (regex en strings)
# ───────────────────────────────────────────────────────────────────
# TODO: 
# ───── Operadores aritméticos ─────
t_PLUS      = r'\+'
t_MINUS     = r'-'
t_TIMES_OP  = r'\*'
t_DIVIDE    = r'/'

# ───── Operadores relacionales ─────
# IMPORTANTE: los de 2 caracteres deben declararse ANTES que los de 1
t_EQ        = r'=='
t_NEQ       = r'!='
t_GTE       = r'>='
t_LTE       = r'<='
t_GT        = r'>'
t_LT        = r'<'

# ───── Asignación ─────
t_ASSIGN    = r'='

# ───── Delimitadores ─────
t_SEMICOLON = r';'
t_LPAREN    = r'\('
t_RPAREN    = r'\)'


# ───────────────────────────────────────────────────────────────────
# 4. CARACTERES A IGNORAR
# ───────────────────────────────────────────────────────────────────
t_ignore = ' \t'


# ───────────────────────────────────────────────────────────────────
# 5. REGLAS CON FUNCIÓN (el orden SÍ importa)
# ───────────────────────────────────────────────────────────────────

# TODO: comentarios de una línea (# y/o //)
# ───── Comentario de una línea con // ─────
def t_COMENTARIO(t):
    r'//[^\n]*'
    pass  # Se descarta, no retorna token

# TODO: cadenas entre comillas
# ───── Cadena entre comillas dobles (sin escapes) ─────
def t_STRING(t):
    r'"[^"\n]*"'
    t.value = t.value[1:-1]  # Quitamos las comillas de los extremos
    return t

# TODO: números (enteros y decimales)
# ───── Número entero o decimal ─────
def t_NUMBER(t):
    r'\d+(\.\d+)?'
    t.value = float(t.value) if '.' in t.value else int(t.value)
    return t


# TODO: identificador — CRÍTICO: consultar diccionario de reservadas
# ───── Identificador — resuelve palabras reservadas ─────
def t_ID(t):
    r'[A-Za-z_][A-Za-z0-9_]*'
    t.type = reservadas.get(t.value, 'ID')
    return t

# TODO: contar saltos de línea
# ───── Contar saltos de línea ─────
def t_newline(t):
    r'\n+'
    t.lexer.lineno += len(t.value)
    # No retorna token, pero sí actualiza el contador de líneas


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
    col = columna(t.lexer.lexdata, t)
    mensaje = (f"[Error léxico] Línea {t.lineno}, columna {col}: "
               f"caracter ilegal '{t.value[0]}'")
    errores_lexicos.append(mensaje)
    print(mensaje)
    t.lexer.skip(1)  


# ───────────────────────────────────────────────────────────────────
# 8. CONSTRUIR EL LEXER
# ───────────────────────────────────────────────────────────────────
# TODO: descomentar cuando haya reglas de tokens definidas
lexer = lex.lex()


# ───────────────────────────────────────────────────────────────────
# 9. MODO PRUEBA DIRECTO:  python lexer.py archivo.dsl
# ───────────────────────────────────────────────────────────────────
if __name__ == '__main__':
    import sys

    if len(sys.argv) < 2:
        print("Uso: python lexer.py <archivo.dsl>")
        sys.exit(1)

    try:
        with open(sys.argv[1], 'r', encoding='utf-8') as f:
            data = f.read()
    except FileNotFoundError:
        print(f"Error: no se encontró el archivo '{sys.argv[1]}'")
        sys.exit(1)

    lexer.input(data)
    print(f"{'TOKEN':<15} {'VALOR':<25} UBICACIÓN")
    print('-' * 60)
    for tok in lexer:
        col = columna(data, tok)
        print(f"{tok.type:<15} {str(tok.value):<25} línea {tok.lineno}, col {col}")

    if errores_lexicos:
        print(f"\n⚠️  Se encontraron {len(errores_lexicos)} errores léxicos.")
    else:
        print("\n✅ Sin errores léxicos.")
