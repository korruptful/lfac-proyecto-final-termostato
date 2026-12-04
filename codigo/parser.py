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
# TODO: descomentar cuando el lexer tenga tokens definidos
# from lexer import tokens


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
    """Clase base de todos los nodos del AST."""
    pass


# TODO: definir aquí las demás clases de nodos


# ═══════════════════════════════════════════════════════════════════
#  PRECEDENCIA Y ASOCIATIVIDAD  (Integrante 2)
# ═══════════════════════════════════════════════════════════════════
# TODO: declarar precedencia para evitar conflictos reduce/reduce.
# Formato:  ('left' | 'right' | 'nonassoc', 'TOKEN1', 'TOKEN2', ...)
# Orden: de MENOR a MAYOR precedencia.
#
# precedence = (
#     ('left', 'OR'),
#     ('left', 'AND'),
#     ...
# )


# ═══════════════════════════════════════════════════════════════════
#  REGLAS DE LA GRAMÁTICA  (Integrante 2)
# ═══════════════════════════════════════════════════════════════════
# Convención: cada regla p_ devuelve un nodo del AST en p[0].
#
# Patrón mínimo:
#   def p_sentencia_si(p):
#       """sentencia : IF expr THEN sentencias ENDIF"""
#       p[0] = Si(p[2], p[4], [], linea=p.lineno(1))
#
# TODO: escribir las reglas para:
#   - programa, sentencias (lista), sentencia
#   - asignacion
#   - comandos del dominio (con y sin argumentos)
#   - estructura_if, estructura_repeat, bloque
#   - expr (con todos los operadores + variable + literal)


# ═══════════════════════════════════════════════════════════════════
#  MANEJO DE ERRORES SINTÁCTICOS
# ═══════════════════════════════════════════════════════════════════
errores_sintacticos = []


def p_error(p):
    # TODO: formatear mensaje con línea y columna del token problemático,
    #       guardarlo en errores_sintacticos, imprimirlo,
    #       y llamar parser.errok() para recuperación básica.
    # Si p es None, indica fin de archivo inesperado.
    pass


# ═══════════════════════════════════════════════════════════════════
#  CONSTRUIR EL PARSER
# ═══════════════════════════════════════════════════════════════════
# TODO: descomentar cuando haya reglas definidas
# parser = yacc.yacc()


# ═══════════════════════════════════════════════════════════════════
#  IMPRESOR DEL AST (para --debug)  — Integrante 3
# ═══════════════════════════════════════════════════════════════════
def imprimir_ast(nodo, nivel=0):
    """Imprime el AST de forma indentada."""
    # TODO: recorrer el AST recursivamente e imprimir cada nodo con su línea.
    # Sugerencia: usar vars(nodo) para listar los atributos.
    pass


# ═══════════════════════════════════════════════════════════════════
#  MODO PRUEBA DIRECTO:  python parser.py archivo.dsl
# ═══════════════════════════════════════════════════════════════════
if __name__ == '__main__':
    import sys

    if len(sys.argv) < 2:
        print("Uso: python parser.py <archivo.dsl>")
        sys.exit(1)

    # TODO: leer el archivo, parsearlo, imprimir el AST
    print("TODO: implementar modo prueba del parser")
