# ═══════════════════════════════════════════════════════════════════
#  main.py — Punto de entrada + Simulador del Termostato
#  Proyecto Final LFAC 2026 — Grupo 1IL-143
#  Roles:
#    - Integrante 3 — wiring general (lexer → parser → semántica → simulación)
#    - Integrante 5 — simulación del termostato
# ═══════════════════════════════════════════════════════════════════
#
# Tareas pendientes de este archivo:
#   1. Parsear argumentos de línea de comandos (archivo, --debug)
#   2. Leer el archivo .dsl
#   3. Encadenar las fases:
#      a) Análisis léxico (si --debug, imprimir tokens)
#      b) Análisis sintáctico → AST (si --debug, imprimir AST)
#      c) Validación semántica (si hay errores, mostrarlos y salir)
#      d) Simulación del termostato
#   4. Clases Termostato (estado) e Interprete (ejecuta el AST)
#
# Recuerda:
#   - La simulación NO ejecuta nada si hay errores léxicos, sintácticos
#     o semánticos. Se reportan todos y se sale.
#   - El simulador va mostrando cada acción con texto claro.
# ═══════════════════════════════════════════════════════════════════

import sys

# TODO: importar lo que hace falta de los otros módulos
# from lexer import lexer, errores_lexicos, columna
# from parser import parser, errores_sintacticos, imprimir_ast, ...
# from semantica import AnalizadorSemantico


# ═══════════════════════════════════════════════════════════════════
#  ESTADO DEL TERMOSTATO  (Integrante 5)
# ═══════════════════════════════════════════════════════════════════
class Termostato:
    """Estado interno del termostato simulado."""
    def __init__(self):
        # TODO: inicializar atributos: temperatura_actual, objetivo,
        #       umbral, calentador (bool), enfriador (bool), log, etc.
        pass

    def __str__(self):
        # TODO: representación legible del estado para imprimir
        return "TODO: estado del termostato"


# ═══════════════════════════════════════════════════════════════════
#  INTÉRPRETE / SIMULADOR  (Integrante 5)
# ═══════════════════════════════════════════════════════════════════
class Interprete:
    def __init__(self, debug=False):
        self.variables = {}
        self.termostato = Termostato()
        self.debug = debug

    def ejecutar(self, ast):
        """Punto de entrada de la simulación."""
        # TODO: visitar el AST y ejecutar cada nodo
        pass

    # TODO: implementar visitadores para cada tipo de nodo
    #   - Programa, Bloque, Asignar, Comando, ComandoConArg
    #   - Si, Repetir
    # Y un evaluador de expresiones para:
    #   - BinOp, UnarioNot, Literal, Variable


# ═══════════════════════════════════════════════════════════════════
#  PUNTO DE ENTRADA  (Integrante 3)
# ═══════════════════════════════════════════════════════════════════
def main():
    if len(sys.argv) < 2:
        print("Uso: python main.py <archivo.dsl> [--debug]")
        sys.exit(1)

    archivo = sys.argv[1]
    debug = '--debug' in sys.argv

    # TODO: abrir el archivo (manejar FileNotFoundError)

    # TODO: 1. Análisis léxico (si debug → imprimir tokens)

    # TODO: 2. Análisis sintáctico → obtener AST
    #       Si hay errores léxicos/sintácticos → mostrarlos y salir

    # TODO: 3. Análisis semántico
    #       Si hay errores semánticos → mostrarlos y salir

    # TODO: 4. Simulación: crear Interprete y llamar a ejecutar(ast)

    print("TODO: implementar el pipeline completo")


if __name__ == '__main__':
    main()
