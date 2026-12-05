# ═══════════════════════════════════════════════════════════════════
#  parser.py — Analizador sintáctico + construcción del AST
#  Proyecto Final LFAC 2026 — Grupo 1IL-143
#  Roles:
#    - Integrante 2: Gramática, reglas p_, precedencia, conflictos
#    - Integrante 3: Clases de nodos del AST y acciones semánticas
# ═══════════════════════════════════════════════════════════════════
#
# Tareas pendientes de este archivo:
#   1. Importar `tokens` del lexer
#   2. Definir las clases de nodos del AST (Integrante 3)
#   3. Declarar precedencia y asociatividad (Integrante 2)
#   4. Escribir las reglas p_ de la gramática (Integrante 2)
#      — cada regla debe devolver un nodo en p[0]
#   5. Implementar p_error con recuperación básica
#   6. Construir el objeto `parser`
#   7. Función para imprimir el AST indentado (--debug)
#
# Recuerda:
#   - Un token crudo NUNCA se devuelve tal cual — siempre envolver en un nodo.
#   - El caso base de una lista debe devolver [p[1]], no p[1].
#   - Cada nodo guarda al menos la línea (p.lineno(N)) para errores semánticos.
#   - El AST debe poder recorrerse MÁS DE UNA VEZ (semántica + simulación):
#     no guardar resultados de ejecución dentro de los nodos.
# ═══════════════════════════════════════════════════════════════════

import ply.yacc as yacc
from lexer import tokens, lexer, columna, errores_lexicos


# ═══════════════════════════════════════════════════════════════════
#  NODOS DEL AST  (Integrante 3)
# ═══════════════════════════════════════════════════════════════════
# TODO: definir una clase por cada construcción de la gramática.
# Ejemplo de patrón recomendado:
#
#   class Nodo:
#       pass
#
#   class Asignar(Nodo):
#       def __init__(self, nombre, expr, linea=0):
#           self.nombre = nombre
#           self.expr = expr
#           self.linea = linea
#
# Sugerencia de nodos a diseñar (el equipo decide los nombres finales):
#   - Programa, Asignar, Comando, ComandoConArg
#   - Si (IF/THEN/ELSE), Repetir (REPEAT), Bloque (BEGIN/END)
#   - BinOp, UnarioNot, Literal, Variable

class Nodo:
    def __init__(self, linea=0):
        self.linea = linea

class Programa(Nodo):
    def __init__(self, sentencias, linea=0):
        super().__init__(linea)
        self.sentencias = sentencias      # lista de nodos

class Asignar(Nodo):
    def __init__(self, nombre, expr, linea=0):
        super().__init__(linea)
        self.nombre = nombre              # str
        self.expr = expr

class Comando(Nodo):                      # HEATER_ON, SHUTDOWN...
    def __init__(self, nombre, linea=0):
        super().__init__(linea)
        self.nombre = nombre

class ComandoConArg(Nodo):                # SET_TEMP, WAIT, ALERT...
    def __init__(self, nombre, arg, linea=0):
        super().__init__(linea)
        self.nombre = nombre
        self.arg = arg                    # nodo, nunca un valor crudo

class Si(Nodo):
    def __init__(self, condicion, entonces, sino, linea=0):
        super().__init__(linea)
        self.condicion = condicion
        self.entonces = entonces          # lista
        self.sino = sino                  # lista; [] si no hay ELSE

class Repetir(Nodo):
    def __init__(self, veces, cuerpo, linea=0):
        super().__init__(linea)
        self.veces = veces                # expresión
        self.cuerpo = cuerpo              # lista

class Bloque(Nodo):
    def __init__(self, sentencias, linea=0):
        super().__init__(linea)
        self.sentencias = sentencias

class BinOp(Nodo):
    def __init__(self, op, izq, der, linea=0):
        super().__init__(linea)
        self.op, self.izq, self.der = op, izq, der

class UnarioNot(Nodo):
    def __init__(self, expr, linea=0):
        super().__init__(linea)
        self.expr = expr

class Negativo(Nodo):                     # menos unario
    def __init__(self, expr, linea=0):
        super().__init__(linea)
        self.expr = expr

class Literal(Nodo):                      # número, string o booleano
    def __init__(self, valor, linea=0):
        super().__init__(linea)
        self.valor = valor

class Variable(Nodo):
    def __init__(self, nombre, linea=0):
        super().__init__(linea)
        self.nombre = nombre

class SentenciaInvalida(Nodo):
    """Ocupa el lugar de una sentencia con error sintáctico."""
    pass


# ═══════════════════════════════════════════════════════════════════
#  PRECEDENCIA Y ASOCIATIVIDAD  (Integrante 2)
# ═══════════════════════════════════════════════════════════════════
precedence = (
    ('left', 'OR'),
    ('left', 'AND'),
    ('right', 'NOT'),
    ('nonassoc', 'EQ', 'NEQ', 'GT', 'LT', 'GTE', 'LTE'),
    ('left', 'PLUS', 'MINUS'),
    ('left', 'TIMES_OP', 'DIVIDE'),
    ('right', 'UMINUS'),      # no es un token: se usa con %prec
)


# ═══════════════════════════════════════════════════════════════════
#  REGLAS DE LA GRAMÁTICA  (Integrante 2)
# ═══════════════════════════════════════════════════════════════════
def p_programa(p):
    """programa : sentencias"""
    p[0] = Programa(p[1], linea=p[1][0].linea)


# ───── Lista de una o más sentencias ─────
def p_sentencias_una(p):
    """sentencias : sentencia"""
    p[0] = [p[1]]             # caso base: una LISTA con un elemento


def p_sentencias_varias(p):
    """sentencias : sentencias sentencia"""
    p[1].append(p[2])
    p[0] = p[1]


# ───── Asignación ─────
def p_sentencia_asignacion(p):
    """sentencia : SET ID ASSIGN expr SEMICOLON"""
    p[0] = Asignar(p[2], p[4], linea=p.lineno(1))


# ───── Comandos del termostato ─────
def p_sentencia_comando(p):
    """sentencia : HEATER_ON SEMICOLON
                 | HEATER_OFF SEMICOLON
                 | COOLER_ON SEMICOLON
                 | COOLER_OFF SEMICOLON
                 | READ_TEMP SEMICOLON
                 | SHUTDOWN SEMICOLON"""
    p[0] = Comando(p[1], linea=p.lineno(1))


def p_sentencia_comando_num(p):
    """sentencia : SET_TEMP expr SEMICOLON
                 | SET_THRESHOLD expr SEMICOLON
                 | WAIT expr SEMICOLON"""
    p[0] = ComandoConArg(p[1], p[2], linea=p.lineno(1))


def p_sentencia_comando_str(p):
    """sentencia : ALERT STRING SEMICOLON
                 | LOG STRING SEMICOLON"""
    texto = Literal(p[2], linea=p.lineno(2))
    p[0] = ComandoConArg(p[1], texto, linea=p.lineno(1))


# ───── Estructuras de control ─────
# ENDIF obligatorio: no existe el conflicto dangling-else.
def p_sentencia_si(p):
    """sentencia : IF expr THEN sentencias ENDIF"""
    p[0] = Si(p[2], p[4], [], linea=p.lineno(1))


def p_sentencia_si_sino(p):
    """sentencia : IF expr THEN sentencias ELSE sentencias ENDIF"""
    p[0] = Si(p[2], p[4], p[6], linea=p.lineno(1))


def p_sentencia_repetir(p):
    """sentencia : REPEAT expr TIMES sentencias ENDREPEAT"""
    p[0] = Repetir(p[2], p[4], linea=p.lineno(1))


def p_sentencia_bloque(p):
    """sentencia : BEGIN sentencias END"""
    p[0] = Bloque(p[2], linea=p.lineno(1))


# ───── Recuperación: descarta hasta el siguiente ';' ─────
def p_sentencia_error(p):
    """sentencia : error SEMICOLON"""
    p[0] = SentenciaInvalida(linea=p.lineno(2))
    p.parser.errok()          # ya estamos sincronizados


# ───── Expresiones ─────
def p_expr_binaria(p):
    """expr : expr OR expr
            | expr AND expr
            | expr EQ expr
            | expr NEQ expr
            | expr GT expr
            | expr LT expr
            | expr GTE expr
            | expr LTE expr
            | expr PLUS expr
            | expr MINUS expr
            | expr TIMES_OP expr
            | expr DIVIDE expr"""
    p[0] = BinOp(p[2], p[1], p[3], linea=p.lineno(2))


def p_expr_not(p):
    """expr : NOT expr"""
    p[0] = UnarioNot(p[2], linea=p.lineno(1))


def p_expr_negativo(p):
    """expr : MINUS expr %prec UMINUS"""
    p[0] = Negativo(p[2], linea=p.lineno(1))


def p_expr_parentesis(p):
    """expr : LPAREN expr RPAREN"""
    p[0] = p[2]               # el árbol ya expresa la agrupación


def p_expr_literal(p):
    """expr : NUMBER
            | STRING"""
    p[0] = Literal(p[1], linea=p.lineno(1))


def p_expr_booleano(p):
    """expr : TRUE
            | FALSE"""
    p[0] = Literal(p[1] == 'TRUE', linea=p.lineno(1))


def p_expr_variable(p):
    """expr : ID"""
    p[0] = Variable(p[1], linea=p.lineno(1))


# ═══════════════════════════════════════════════════════════════════
#  MANEJO DE ERRORES SINTÁCTICOS
# ═══════════════════════════════════════════════════════════════════
errores_sintacticos = []


def p_error(p):
    # Solo informa. La recuperación la hace la regla 'error SEMICOLON',
    # que llama a errok(). Llamarlo aquí anularía esa regla.
    if p is None:             # se acabó el archivo
        texto = lexer.lexdata
        linea = texto.count('\n') + 1
        col = len(texto) - texto.rfind('\n')
        detalle = "fin de archivo inesperado (¿falta ';', ENDIF, ENDREPEAT o END?)"
    else:
        linea = p.lineno
        col = columna(p.lexer.lexdata, p)
        detalle = f"no se esperaba '{p.value}'"

    mensaje = f"[Error sintáctico] Línea {linea}, columna {col}: {detalle}"
    errores_sintacticos.append(mensaje)
    print(mensaje)


# ═══════════════════════════════════════════════════════════════════
#  CONSTRUIR EL PARSER
# ═══════════════════════════════════════════════════════════════════
parser = yacc.yacc()


# ═══════════════════════════════════════════════════════════════════
#  IMPRESOR DEL AST (para --debug)  — Integrante 3
# ═══════════════════════════════════════════════════════════════════
def imprimir_ast(nodo, nivel=0):
    """Imprime el AST de forma indentada."""
    sangria = '  ' * nivel
    if nodo is None:
        print(f"{sangria}(sin árbol)")
        return

    simples, hijos = [], []
    for nombre, valor in vars(nodo).items():
        if nombre == 'linea':
            continue
        if isinstance(valor, (Nodo, list)):
            hijos.append((nombre, valor))
        else:
            simples.append(f"{nombre}={valor!r}")

    datos = ' '.join(simples)
    print(f"{sangria}{type(nodo).__name__} {datos} (línea {nodo.linea})")

    for nombre, valor in hijos:
        print(f"{sangria}  {nombre}:")
        for hijo in (valor if isinstance(valor, list) else [valor]):
            imprimir_ast(hijo, nivel + 2)


# ═══════════════════════════════════════════════════════════════════
#  MODO PRUEBA DIRECTO:  python parser.py archivo.dsl
# ═══════════════════════════════════════════════════════════════════
if __name__ == '__main__':
    import sys

    if len(sys.argv) != 2:
        print("Uso: python parser.py <archivo.dsl>")
        sys.exit(1)

    try:
        with open(sys.argv[1], 'r', encoding='utf-8') as f:
            data = f.read()
    except FileNotFoundError:
        print(f"Error: no se encontró el archivo '{sys.argv[1]}'")
        sys.exit(1)

    ast = parser.parse(data, lexer=lexer)

    if errores_lexicos or errores_sintacticos:
        print(f"\n{len(errores_lexicos)} error(es) léxico(s), "
              f"{len(errores_sintacticos)} sintáctico(s).")
        sys.exit(1)

    imprimir_ast(ast)
