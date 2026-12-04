# ═══════════════════════════════════════════════════════════════════
#  semantica.py — Validación semántica sobre el AST
#  Proyecto Final LFAC 2026 — Grupo 1IL-143
#  Rol: Integrante 4 — Validación Semántica
# ═══════════════════════════════════════════════════════════════════
#
# Tareas pendientes de este archivo:
#   1. Importar las clases de nodos del parser
#   2. Implementar una clase `AnalizadorSemantico` que:
#      - mantenga una tabla de símbolos
#      - recorra el AST con un patrón visitor
#      - acumule errores (no se detenga en el primero)
#   3. Implementar AL MENOS 2 validaciones semánticas (el PDF exige 2)
#   4. Modo prueba directo
#
# Ideas de validaciones propias del dominio del termostato
# (el equipo elige qué incluir — mínimo 2):
#   - Uso de variables no declaradas
#   - Rango físico de temperatura (ej. -50 a 100 °C)
#   - Comparación entre tipos incompatibles (string vs número)
#   - REPEAT con número negativo o no entero
#   - WAIT con tiempo negativo
#   - Comandos que exigen argumento obligatorio
#
# Recuerda:
#   - Los mensajes deben indicar TIPO (semántico), LÍNEA y mensaje claro.
#   - El analizador NO debe terminar el programa al primer error.
# ═══════════════════════════════════════════════════════════════════

# TODO: importar las clases de nodos que necesites del parser
# from parser import Programa, Asignar, Comando, ComandoConArg, ...


# ───────────────────────────────────────────────────────────────────
# Constantes del dominio (el equipo decide los valores)
# ───────────────────────────────────────────────────────────────────
# TODO: ejemplo →  TEMP_MIN = -50 ; TEMP_MAX = 100


class AnalizadorSemantico:
    def __init__(self):
        self.simbolos = {}   # Tabla de símbolos: nombre → tipo inferido
        self.errores = []    # Lista de mensajes de error acumulados

    # ───────────────────────────────────────────────────────────
    # API pública
    # ───────────────────────────────────────────────────────────
    def analizar(self, ast):
        """Recorre el AST y acumula errores. Devuelve la lista."""
        # TODO: llamar al método _visit sobre la raíz del AST
        return self.errores

    # ───────────────────────────────────────────────────────────
    # Dispatcher del patrón visitor
    # ───────────────────────────────────────────────────────────
    def _visit(self, nodo):
        # TODO: resolver qué método llamar según type(nodo).__name__
        # Patrón sugerido:  metodo = getattr(self, f'_v_{type(nodo).__name__}', None)
        pass

    # ───────────────────────────────────────────────────────────
    # Visitadores específicos (uno por tipo de nodo)
    # ───────────────────────────────────────────────────────────
    # TODO: implementar _v_Programa, _v_Asignar, _v_Comando, _v_Si,
    #       _v_Repetir, _v_BinOp, _v_Variable, _v_Literal, etc.

    # ───────────────────────────────────────────────────────────
    # Validaciones del dominio (funciones auxiliares)
    # ───────────────────────────────────────────────────────────
    # TODO: ej. _validar_temperatura, _validar_wait, etc.

    # ───────────────────────────────────────────────────────────
    # Inferencia de tipo (best-effort)
    # ───────────────────────────────────────────────────────────
    def _tipo_expr(self, nodo):
        """Devuelve 'num', 'str', 'bool' o 'desconocido'."""
        # TODO: inspeccionar el tipo del nodo y devolver un string del tipo
        return 'desconocido'


# ───────────────────────────────────────────────────────────────────
# Modo prueba directo:  python semantica.py archivo.dsl
# ───────────────────────────────────────────────────────────────────
if __name__ == '__main__':
    import sys

    if len(sys.argv) < 2:
        print("Uso: python semantica.py <archivo.dsl>")
        sys.exit(1)

    # TODO: parsear el archivo, correr el analizador, imprimir errores
    print("TODO: implementar modo prueba de la semántica")
