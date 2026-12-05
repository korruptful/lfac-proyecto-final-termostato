# ═══════════════════════════════════════════════════════════════════
#  main.py — Punto de entrada + Simulador del Termostato
#  Proyecto Final LFAC 2026 — Grupo 1IL-143
#  Roles:
#    - Integrante 4 (Edward) — wiring general (lexer → parser → semántica → simulación)
#    - Integrante 3 (Chen)   — simulación del termostato (clases Termostato e Interprete)
# ═══════════════════════════════════════════════════════════════════
#
# Flujo del pipeline:
#   1. Parsear argumentos (archivo.dsl, --debug)
#   2. Leer el archivo .dsl (manejar FileNotFoundError)
#   3. Análisis léxico       →  si hay errores, abortar con sys.exit(1)
#   4. Análisis sintáctico   →  AST; si hay errores, abortar
#   5. Análisis semántico    →  si hay errores, abortar
#   6. Simulación            →  ejecutar el AST con Interprete
#
# Regla de oro: NO se simula si hay errores en cualquier fase previa.
# ═══════════════════════════════════════════════════════════════════

import sys

# ───────────────────────────────────────────────────────────────────
# Importaciones de los módulos del proyecto
# ───────────────────────────────────────────────────────────────────
# Lexer: completo (Integrante 1)
from lexer import lexer, errores_lexicos, columna

# Parser y semántica: aún en desarrollo por sus respectivos dueños.
# Importamos de forma defensiva para que este archivo NO explote
# mientras esos módulos sigan siendo esqueleto. Cuando estén listos,
# el pipeline los usará sin cambios adicionales.

_PARSER_LISTO = False
_SEMANTICA_LISTA = False

try:
    import parser as _parser_mod
    if hasattr(_parser_mod, 'parser') and _parser_mod.parser is not None:
        _PARSER_LISTO = True
except Exception:
    _parser_mod = None

try:
    import semantica as _semantica_mod
    if hasattr(_semantica_mod, 'AnalizadorSemantico'):
        _SEMANTICA_LISTA = True
except Exception:
    _semantica_mod = None


# ═══════════════════════════════════════════════════════════════════
#  ESTADO DEL TERMOSTATO  (Integrante 3 — Chen)
# ═══════════════════════════════════════════════════════════════════
class Termostato:
    """Estado interno del termostato simulado."""
    def __init__(self):
        # TODO (Chen): inicializar atributos: temperatura_actual, objetivo,
        #       umbral, calentador (bool), enfriador (bool), log, etc.
        pass

    def __str__(self):
        # TODO (Chen): representación legible del estado para imprimir
        return "TODO: estado del termostato"


# ═══════════════════════════════════════════════════════════════════
#  INTÉRPRETE / SIMULADOR  (Integrante 3 — Chen)
# ═══════════════════════════════════════════════════════════════════
class Interprete:
    def __init__(self, debug=False):
        self.variables = {}
        self.termostato = Termostato()
        self.debug = debug

    def ejecutar(self, ast):
        """Punto de entrada de la simulación."""
        # TODO (Chen): visitar el AST y ejecutar cada nodo
        pass

    # TODO (Chen): implementar visitadores para cada tipo de nodo
    #   - Programa, Bloque, Asignar, Comando, ComandoConArg
    #   - Si, Repetir
    # Y un evaluador de expresiones para:
    #   - BinOp, UnarioNot, Literal, Variable


# ═══════════════════════════════════════════════════════════════════
#  PIPELINE  (Integrante 4 — Edward)
# ═══════════════════════════════════════════════════════════════════

def _imprimir_tokens(data):
    """Modo --debug: vuelca la tabla de tokens que produce el lexer."""
    lexer.input(data)
    print("─" * 60)
    print(f"{'TOKEN':<15} {'VALOR':<25} UBICACIÓN")
    print("─" * 60)
    for tok in lexer:
        col = columna(data, tok)
        print(f"{tok.type:<15} {str(tok.value):<25} línea {tok.lineno}, col {col}")
    print("─" * 60)


def _correr_lexer(data, debug=False):
    """Fase 1 — Análisis léxico. Devuelve True si no hubo errores."""
    # Reseteamos el buffer de errores por si se corrieron pruebas previas
    errores_lexicos.clear()
    lexer.lineno = 1

    if debug:
        print("\n[1/4] Análisis léxico")
        _imprimir_tokens(data)

    # Validamos corriendo el lexer una vez; t_error llena errores_lexicos
    lexer.input(data)
    for _ in lexer:
        pass

    if errores_lexicos:
        print(f"\n❌ {len(errores_lexicos)} error(es) léxico(s):")
        for e in errores_lexicos:
            print(f"   {e}")
        return False
    return True


def _correr_parser(data, debug=False):
    """Fase 2 — Análisis sintáctico. Devuelve (ok, ast)."""
    if not _PARSER_LISTO:
        print("\n⚠️  Parser aún no implementado (Integrante 2). "
              "Se detiene el pipeline después del lexer.")
        return False, None

    if debug:
        print("\n[2/4] Análisis sintáctico")

    if hasattr(_parser_mod, 'errores_sintacticos'):
        _parser_mod.errores_sintacticos.clear()

    # Reiniciamos contador de línea del lexer antes de parsear
    lexer.lineno = 1
    ast = _parser_mod.parser.parse(data, lexer=lexer)

    errores = getattr(_parser_mod, 'errores_sintacticos', [])
    if errores:
        print(f"\n❌ {len(errores)} error(es) sintáctico(s):")
        for e in errores:
            print(f"   {e}")
        return False, None

    if debug and hasattr(_parser_mod, 'imprimir_ast'):
        print("\n─── AST ───")
        _parser_mod.imprimir_ast(ast)
        print("───────────")

    return True, ast


def _correr_semantica(ast, debug=False):
    """Fase 3 — Análisis semántico. Devuelve True si no hubo errores."""
    if not _SEMANTICA_LISTA:
        print("\n⚠️  Semántica aún no implementada (Integrante 3). "
              "Se detiene el pipeline antes de la simulación.")
        return False

    if debug:
        print("\n[3/4] Análisis semántico")

    analizador = _semantica_mod.AnalizadorSemantico()
    errores = analizador.analizar(ast)

    if errores:
        print(f"\n❌ {len(errores)} error(es) semántico(s):")
        for e in errores:
            print(f"   {e}")
        return False

    if debug:
        print("   ✅ Sin errores semánticos")
    return True


def _correr_simulacion(ast, debug=False):
    """Fase 4 — Simulación del termostato."""
    if debug:
        print("\n[4/4] Simulación\n" + "─" * 60)
    interprete = Interprete(debug=debug)
    interprete.ejecutar(ast)
    if debug:
        print("─" * 60)


# ═══════════════════════════════════════════════════════════════════
#  PUNTO DE ENTRADA
# ═══════════════════════════════════════════════════════════════════
def _uso():
    print("Uso: python main.py <archivo.dsl> [--debug]")
    print("     --debug  muestra tokens, AST y trazas de cada fase")


def main():
    # ───── Argumentos ─────
    argv = sys.argv[1:]
    if not argv or '-h' in argv or '--help' in argv:
        _uso()
        sys.exit(0 if argv else 1)

    debug = '--debug' in argv
    archivos = [a for a in argv if not a.startswith('--')]
    if len(archivos) != 1:
        _uso()
        sys.exit(1)

    archivo = archivos[0]

    # ───── Lectura del archivo ─────
    try:
        with open(archivo, 'r', encoding='utf-8') as f:
            data = f.read()
    except FileNotFoundError:
        print(f"❌ Error: no se encontró el archivo '{archivo}'")
        sys.exit(1)
    except PermissionError:
        print(f"❌ Error: sin permisos para leer '{archivo}'")
        sys.exit(1)
    except UnicodeDecodeError as e:
        print(f"❌ Error: '{archivo}' no es UTF-8 válido ({e})")
        sys.exit(1)

    if debug:
        print(f"📄 Procesando: {archivo}")

    # ───── Pipeline ─────
    if not _correr_lexer(data, debug):
        sys.exit(1)

    ok, ast = _correr_parser(data, debug)
    if not ok:
        sys.exit(1)

    if not _correr_semantica(ast, debug):
        sys.exit(1)

    _correr_simulacion(ast, debug)


if __name__ == '__main__':
    main()
