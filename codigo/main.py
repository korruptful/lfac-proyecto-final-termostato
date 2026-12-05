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
    # Nodos de expresión que usa el evaluador del Interprete (Chen)
    from parser import Literal, Variable, BinOp, UnarioNot, Negativo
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
class ErrorEjecucion(Exception):
    """Error que solo se puede detectar al simular (ej. división entre
    una variable que vale 0)."""
    def __init__(self, linea, mensaje):
        super().__init__(f"[Error de ejecución] Línea {linea}: {mensaje}")


class Apagado(Exception):
    """Se lanza con SHUTDOWN para cortar la ejecución del programa."""


class Termostato:
    """Estado interno del termostato simulado.

    Modelo físico (1 unidad de WAIT = 1 minuto):
      - Calentador encendido:  +1.0 °C por minuto
      - Enfriador encendido:   -1.0 °C por minuto
      - Ambos apagados: la temperatura deriva 0.5 °C/min hacia el ambiente.
      - Control automático: si hay objetivo, el calentador se apaga solo al
        llegar a objetivo + umbral y el enfriador al bajar a objetivo - umbral.
    """
    TEMP_AMBIENTE = 20.0
    VEL_CALENTADOR = 1.0
    VEL_ENFRIADOR = 1.0
    VEL_DERIVA = 0.5
    LIMITE_SEGURO = (5.0, 40.0)   # fuera de esto se emite alerta automática

    def __init__(self):
        self.temperatura_actual = self.TEMP_AMBIENTE
        self.objetivo = None
        self.umbral = 1.0
        self.calentador = False
        self.enfriador = False
        self.encendido = True
        self.minuto = 0
        self.log = []           # mensajes de LOG
        self.alertas = []       # mensajes de ALERT y alertas automáticas

    # ───── Salida ─────
    def evento(self, icono, texto):
        print(f"[t={self.minuto:>3} min] {icono} {texto}")

    # ───── Paso del tiempo ─────
    def avanzar(self, minutos):
        for _ in range(minutos):
            self.minuto += 1
            if self.calentador:
                self.temperatura_actual += self.VEL_CALENTADOR
            if self.enfriador:
                self.temperatura_actual -= self.VEL_ENFRIADOR
            if not self.calentador and not self.enfriador:
                diferencia = self.TEMP_AMBIENTE - self.temperatura_actual
                paso = min(abs(diferencia), self.VEL_DERIVA)
                self.temperatura_actual += paso if diferencia > 0 else -paso
            self.temperatura_actual = round(self.temperatura_actual, 2)
            self._control_automatico()
            self._vigilar_seguridad()

    def _control_automatico(self):
        if self.objetivo is None:
            return
        if self.calentador and self.temperatura_actual >= self.objetivo + self.umbral:
            self.calentador = False
            self.evento("🤖", f"Objetivo alcanzado ({self.temperatura_actual} °C): "
                             f"calentador APAGADO automáticamente")
        if self.enfriador and self.temperatura_actual <= self.objetivo - self.umbral:
            self.enfriador = False
            self.evento("🤖", f"Objetivo alcanzado ({self.temperatura_actual} °C): "
                             f"enfriador APAGADO automáticamente")

    def _vigilar_seguridad(self):
        bajo, alto = self.LIMITE_SEGURO
        if not (bajo <= self.temperatura_actual <= alto):
            msg = f"Temperatura insegura: {self.temperatura_actual} °C"
            if not self.alertas or self.alertas[-1] != msg:
                self.alertas.append(msg)
                self.evento("⚠️ ", f"ALERTA AUTOMÁTICA: {msg}")

    def __str__(self):
        on = lambda b: "ON" if b else "OFF"
        objetivo = f"{self.objetivo} °C" if self.objetivo is not None else "—"
        return (f"Temperatura: {self.temperatura_actual} °C | "
                f"Objetivo: {objetivo} (±{self.umbral}) | "
                f"Calentador: {on(self.calentador)} | "
                f"Enfriador: {on(self.enfriador)} | "
                f"Sistema: {'ENCENDIDO' if self.encendido else 'APAGADO'}")


# ═══════════════════════════════════════════════════════════════════
#  INTÉRPRETE / SIMULADOR  (Integrante 3 — Chen)
# ═══════════════════════════════════════════════════════════════════
class Interprete:
    MAX_REPETICIONES = 10_000     # protección contra bucles gigantes

    def __init__(self, debug=False):
        self.variables = {}
        self.termostato = Termostato()
        self.debug = debug

    def ejecutar(self, ast):
        """Punto de entrada de la simulación. Recorre el AST (segunda
        pasada, después de la semántica) sin modificarlo."""
        t = self.termostato
        t.evento("▶️ ", f"Inicio de simulación — {t}")
        try:
            self._exec(ast)
        except Apagado:
            pass
        except ErrorEjecucion as e:
            print(f"\n❌ {e}")
            sys.exit(1)
        self._resumen()

    # ───────────────────────────────────────────────────────────
    # Dispatcher de sentencias
    # ───────────────────────────────────────────────────────────
    def _exec(self, nodo):
        metodo = getattr(self, f'_x_{type(nodo).__name__}', None)
        if metodo is None:
            raise ErrorEjecucion(nodo.linea,
                                 f"no se sabe ejecutar {type(nodo).__name__}")
        metodo(nodo)

    def _exec_lista(self, sentencias):
        for s in sentencias:
            self._exec(s)

    def _x_Programa(self, nodo):
        self._exec_lista(nodo.sentencias)

    def _x_Bloque(self, nodo):
        self._exec_lista(nodo.sentencias)

    def _x_SentenciaInvalida(self, nodo):
        pass

    def _x_Asignar(self, nodo):
        valor = self._eval(nodo.expr)
        self.variables[nodo.nombre] = valor
        if self.debug:
            print(f"           · {nodo.nombre} = {self._fmt(valor)}")

    def _x_Si(self, nodo):
        if self._eval(nodo.condicion):
            self._exec_lista(nodo.entonces)
        else:
            self._exec_lista(nodo.sino)

    def _x_Repetir(self, nodo):
        veces = self._eval(nodo.veces)
        if veces < 0 or veces != int(veces):
            raise ErrorEjecucion(nodo.linea, f"REPEAT {veces}: se esperaba un "
                                             f"entero no negativo")
        if veces > self.MAX_REPETICIONES:
            raise ErrorEjecucion(nodo.linea, f"REPEAT {veces} supera el máximo "
                                             f"de {self.MAX_REPETICIONES}")
        for i in range(int(veces)):
            if self.debug:
                print(f"           · REPEAT vuelta {i + 1}/{int(veces)}")
            self._exec_lista(nodo.cuerpo)

    def _x_Comando(self, nodo):
        t = self.termostato
        c = nodo.nombre
        if c == 'HEATER_ON':
            if t.enfriador:
                t.enfriador = False
                t.evento("❄️ ", "Enfriador APAGADO (no pueden funcionar ambos)")
            t.calentador = True
            t.evento("🔥", f"Calentador ENCENDIDO  | Temp: {t.temperatura_actual} °C")
        elif c == 'HEATER_OFF':
            t.calentador = False
            t.evento("🔥", f"Calentador APAGADO    | Temp: {t.temperatura_actual} °C")
        elif c == 'COOLER_ON':
            if t.calentador:
                t.calentador = False
                t.evento("🔥", "Calentador APAGADO (no pueden funcionar ambos)")
            t.enfriador = True
            t.evento("❄️ ", f"Enfriador ENCENDIDO   | Temp: {t.temperatura_actual} °C")
        elif c == 'COOLER_OFF':
            t.enfriador = False
            t.evento("❄️ ", f"Enfriador APAGADO     | Temp: {t.temperatura_actual} °C")
        elif c == 'READ_TEMP':
            t.evento("🌡️ ", f"Lectura: {t.temperatura_actual} °C")
        elif c == 'SHUTDOWN':
            t.calentador = t.enfriador = False
            t.encendido = False
            t.evento("⏻ ", "SHUTDOWN — sistema apagado")
            raise Apagado()

    def _x_ComandoConArg(self, nodo):
        t = self.termostato
        c = nodo.nombre
        valor = self._eval(nodo.arg)
        if c == 'SET_TEMP':
            if not (-50 <= valor <= 100):
                raise ErrorEjecucion(nodo.linea, f"SET_TEMP {valor} fuera de "
                                                 f"rango [-50, 100] °C")
            t.objetivo = valor
            t.evento("🎯", f"Objetivo fijado en {self._fmt(valor)} °C")
        elif c == 'SET_THRESHOLD':
            if valor < 0:
                raise ErrorEjecucion(nodo.linea, f"SET_THRESHOLD {valor} negativo")
            t.umbral = valor
            t.evento("📏", f"Umbral (histéresis) fijado en ±{self._fmt(valor)} °C")
        elif c == 'WAIT':
            if valor < 0:
                raise ErrorEjecucion(nodo.linea, f"WAIT {valor} negativo")
            t.evento("⏳", f"Esperando {self._fmt(valor)} min...")
            t.avanzar(int(round(valor)))
            t.evento("  ", f"→ Temp: {t.temperatura_actual} °C")
        elif c == 'ALERT':
            t.alertas.append(valor)
            t.evento("🚨", f"ALERTA: {valor}")
        elif c == 'LOG':
            t.log.append(valor)
            t.evento("📝", f"LOG: {valor}")

    # ───────────────────────────────────────────────────────────
    # Evaluador de expresiones
    # ───────────────────────────────────────────────────────────
    def _eval(self, nodo):
        if isinstance(nodo, Literal):
            return nodo.valor
        if isinstance(nodo, Variable):
            if nodo.nombre not in self.variables:
                raise ErrorEjecucion(nodo.linea, f"variable '{nodo.nombre}' "
                                                 f"sin valor")
            return self.variables[nodo.nombre]
        if isinstance(nodo, Negativo):
            return -self._eval(nodo.expr)
        if isinstance(nodo, UnarioNot):
            return not self._eval(nodo.expr)
        if isinstance(nodo, BinOp):
            op = nodo.op
            # Cortocircuito: el lado derecho solo se evalúa si hace falta
            if op == 'AND':
                return bool(self._eval(nodo.izq)) and bool(self._eval(nodo.der))
            if op == 'OR':
                return bool(self._eval(nodo.izq)) or bool(self._eval(nodo.der))
            a, b = self._eval(nodo.izq), self._eval(nodo.der)
            if op == '+':  return a + b
            if op == '-':  return a - b
            if op == '*':  return a * b
            if op == '/':
                if b == 0:
                    raise ErrorEjecucion(nodo.linea, "división entre cero")
                return a / b
            if op == '>':  return a > b
            if op == '<':  return a < b
            if op == '>=': return a >= b
            if op == '<=': return a <= b
            if op == '==': return a == b
            if op == '!=': return a != b
        raise ErrorEjecucion(getattr(nodo, 'linea', 0),
                             f"expresión no soportada: {type(nodo).__name__}")

    # ───────────────────────────────────────────────────────────
    # Utilidades
    # ───────────────────────────────────────────────────────────
    @staticmethod
    def _fmt(valor):
        if isinstance(valor, bool):
            return 'TRUE' if valor else 'FALSE'
        if isinstance(valor, float):
            return f"{valor:g}"
        return str(valor)

    def _resumen(self):
        t = self.termostato
        print("\n" + "═" * 60)
        print("📊 Estado final del termostato")
        print(f"   {t}")
        print(f"   Tiempo simulado: {t.minuto} min | "
              f"LOGs: {len(t.log)} | Alertas: {len(t.alertas)}")
        if self.variables:
            vars_txt = ', '.join(f"{k}={self._fmt(v)}" for k, v in self.variables.items())
            print(f"   Variables: {vars_txt}")
        print("═" * 60)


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
