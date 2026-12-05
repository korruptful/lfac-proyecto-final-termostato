# ═══════════════════════════════════════════════════════════════════
#  semantica.py — Validación semántica sobre el AST
#  Proyecto Final LFAC 2026 — Grupo 1IL-143
#  Rol: Integrante 3 (Jorge Chen) — Semántica + Simulación
# ═══════════════════════════════════════════════════════════════════
#
# Recorre el AST con un patrón visitor y ACUMULA errores (no se detiene
# en el primero). Mantiene una tabla de símbolos:
#
#     nombre  →  {'tipo': 'num'|'str'|'bool'|'desconocido',
#                 'valor': valor constante conocido o None,
#                 'linea': línea donde se declaró}
#
# El valor constante se usa para validar casos como:
#     SET veces = -3;
#     REPEAT veces TIMES ...      ← se detecta aunque sea una variable
#
# Validaciones implementadas
#   Generales del lenguaje:
#     S1. Uso de variable no declarada (sin SET previo)
#     S2. Tipos incompatibles en operadores (aritméticos, relacionales,
#         lógicos) y en comparaciones == / != entre tipos distintos
#     S3. Condición de IF que no es booleana
#     S4. Variable que cambia de tipo en una reasignación
#     S5. División entre cero con divisor constante
#   Propias del dominio del termostato:
#     D1. SET_TEMP fuera del rango físico [TEMP_MIN, TEMP_MAX]
#     D2. SET_THRESHOLD negativo o mayor que UMBRAL_MAX
#     D3. WAIT con tiempo negativo
#     D4. REPEAT con número de veces negativo o no entero
#     D5. Argumento de SET_TEMP / SET_THRESHOLD / WAIT / REPEAT no numérico
#
# El AST NO se modifica: se puede recorrer otra vez en la simulación.
# ═══════════════════════════════════════════════════════════════════

from parser import (Programa, Asignar, Comando, ComandoConArg, Si,
                    Repetir, Bloque, BinOp, UnarioNot, Negativo,
                    Literal, Variable, SentenciaInvalida)


# ───────────────────────────────────────────────────────────────────
# Constantes del dominio
# ───────────────────────────────────────────────────────────────────
TEMP_MIN = -50        # °C — límite físico inferior del termostato
TEMP_MAX = 100        # °C — límite físico superior del termostato
UMBRAL_MAX = 20       # °C — histéresis máxima razonable

OPS_ARITMETICOS = {'+', '-', '*', '/'}
OPS_ORDEN = {'>', '<', '>=', '<='}
OPS_IGUALDAD = {'==', '!='}
OPS_LOGICOS = {'AND', 'OR'}

DESCONOCIDO = 'desconocido'


def tipo_de_valor(valor):
    """Tipo del DSL para un valor de Python. OJO: bool antes que int,
    porque en Python True es instancia de int."""
    if isinstance(valor, bool):
        return 'bool'
    if isinstance(valor, (int, float)):
        return 'num'
    if isinstance(valor, str):
        return 'str'
    return DESCONOCIDO


class AnalizadorSemantico:
    def __init__(self):
        self.simbolos = {}   # Tabla de símbolos
        self.errores = []    # Mensajes acumulados

    # ───────────────────────────────────────────────────────────
    # API pública
    # ───────────────────────────────────────────────────────────
    def analizar(self, ast):
        """Recorre el AST y acumula errores. Devuelve la lista."""
        self.simbolos = {}
        self.errores = []
        if ast is not None:
            self._visit(ast)
        return self.errores

    def _error(self, linea, mensaje):
        self.errores.append(f"[Error semántico] Línea {linea}: {mensaje}")

    # ───────────────────────────────────────────────────────────
    # Dispatcher del patrón visitor
    # ───────────────────────────────────────────────────────────
    def _visit(self, nodo):
        metodo = getattr(self, f'_v_{type(nodo).__name__}', None)
        if metodo is None:
            raise NotImplementedError(
                f"Semántica: no hay visitador para {type(nodo).__name__}")
        return metodo(nodo)

    def _visit_lista(self, sentencias):
        for s in sentencias:
            self._visit(s)

    # ───────────────────────────────────────────────────────────
    # Sentencias
    # ───────────────────────────────────────────────────────────
    def _v_Programa(self, nodo):
        self._visit_lista(nodo.sentencias)

    def _v_Bloque(self, nodo):
        self._visit_lista(nodo.sentencias)

    def _v_SentenciaInvalida(self, nodo):
        pass   # ya se reportó como error sintáctico

    def _v_Asignar(self, nodo):
        tipo, valor = self._visit(nodo.expr)
        previo = self.simbolos.get(nodo.nombre)

        # S4 — una variable no puede cambiar de tipo
        if (previo and previo['tipo'] != DESCONOCIDO and tipo != DESCONOCIDO
                and previo['tipo'] != tipo):
            self._error(nodo.linea,
                        f"la variable '{nodo.nombre}' es de tipo "
                        f"{previo['tipo']} (declarada en línea "
                        f"{previo['linea']}) y no puede recibir un valor {tipo}")
            return

        self.simbolos[nodo.nombre] = {
            'tipo': tipo if tipo != DESCONOCIDO or not previo else previo['tipo'],
            'valor': valor,
            'linea': previo['linea'] if previo else nodo.linea,
        }

    def _v_Comando(self, nodo):
        pass   # HEATER_ON, COOLER_OFF, READ_TEMP, SHUTDOWN... sin argumentos

    def _v_ComandoConArg(self, nodo):
        tipo, valor = self._visit(nodo.arg)

        if nodo.nombre in ('ALERT', 'LOG'):
            return   # el parser garantiza que el argumento es un STRING

        # D5 — los demás comandos exigen un número
        if not self._exigir(tipo, 'num', nodo.linea,
                            f"{nodo.nombre} requiere un valor numérico"):
            return
        if valor is None:
            return   # no se conoce en compilación; se valida al simular

        if nodo.nombre == 'SET_TEMP':                          # D1
            if not (TEMP_MIN <= valor <= TEMP_MAX):
                self._error(nodo.linea,
                            f"SET_TEMP {valor} está fuera del rango físico "
                            f"del termostato [{TEMP_MIN}, {TEMP_MAX}] °C")
        elif nodo.nombre == 'SET_THRESHOLD':                   # D2
            if not (0 <= valor <= UMBRAL_MAX):
                self._error(nodo.linea,
                            f"SET_THRESHOLD {valor} inválido: el umbral debe "
                            f"estar entre 0 y {UMBRAL_MAX} °C")
        elif nodo.nombre == 'WAIT':                            # D3
            if valor < 0:
                self._error(nodo.linea,
                            f"WAIT {valor}: el tiempo de espera no puede "
                            f"ser negativo")

    def _v_Si(self, nodo):
        tipo, _ = self._visit(nodo.condicion)
        self._exigir(tipo, 'bool', nodo.linea,                 # S3
                     "la condición del IF debe ser booleana")

        self._visit_lista(nodo.entonces)
        self._visit_lista(nodo.sino)
        # Tras un IF no se sabe qué rama corrió: los valores asignados
        # dentro de las ramas dejan de ser constantes conocidas.
        self._olvidar_valores(nodo.entonces + nodo.sino)

    def _v_Repetir(self, nodo):
        tipo, valor = self._visit(nodo.veces)
        if self._exigir(tipo, 'num', nodo.linea,               # D5
                        "REPEAT requiere un número de veces numérico"):
            if valor is not None and (valor < 0 or valor != int(valor)):
                self._error(nodo.linea,                        # D4
                            f"REPEAT {valor} TIMES inválido: el número de "
                            f"repeticiones debe ser un entero no negativo")

        # Las variables que cambian en el cuerpo no tienen un valor fijo
        # en cada vuelta: se olvidan ANTES y DESPUÉS de recorrerlo.
        self._olvidar_valores(nodo.cuerpo)
        self._visit_lista(nodo.cuerpo)
        self._olvidar_valores(nodo.cuerpo)

    # ───────────────────────────────────────────────────────────
    # Expresiones: devuelven (tipo, valor_constante_o_None)
    # ───────────────────────────────────────────────────────────
    def _v_Literal(self, nodo):
        return tipo_de_valor(nodo.valor), nodo.valor

    def _v_Variable(self, nodo):
        simbolo = self.simbolos.get(nodo.nombre)
        if simbolo is None:                                    # S1
            self._error(nodo.linea,
                        f"la variable '{nodo.nombre}' se usa sin haber "
                        f"sido declarada con SET")
            return DESCONOCIDO, None   # evita errores en cascada
        return simbolo['tipo'], simbolo['valor']

    def _v_Negativo(self, nodo):
        tipo, valor = self._visit(nodo.expr)
        self._exigir(tipo, 'num', nodo.linea,
                     "el menos unario solo se aplica a números")
        return 'num', (-valor if tipo == 'num' and valor is not None else None)

    def _v_UnarioNot(self, nodo):
        tipo, valor = self._visit(nodo.expr)
        self._exigir(tipo, 'bool', nodo.linea,
                     "NOT solo se aplica a valores booleanos")
        return 'bool', (not valor if tipo == 'bool' and valor is not None else None)

    def _v_BinOp(self, nodo):
        ti, vi = self._visit(nodo.izq)
        td, vd = self._visit(nodo.der)
        op = nodo.op

        if op in OPS_ARITMETICOS:
            ok = (self._exigir(ti, 'num', nodo.linea, f"'{op}' requiere números")
                  & self._exigir(td, 'num', nodo.linea, f"'{op}' requiere números"))
            if op == '/' and vd == 0 and td == 'num':          # S5
                self._error(nodo.linea, "división entre cero")
                return 'num', None
            return 'num', (self._calcular(op, vi, vd) if ok else None)

        if op in OPS_ORDEN:
            ok = (self._exigir(ti, 'num', nodo.linea, f"'{op}' compara solo números")
                  & self._exigir(td, 'num', nodo.linea, f"'{op}' compara solo números"))
            return 'bool', (self._calcular(op, vi, vd) if ok else None)

        if op in OPS_IGUALDAD:
            if DESCONOCIDO not in (ti, td) and ti != td:       # S2
                self._error(nodo.linea,
                            f"no se puede comparar {ti} con {td} usando '{op}'")
                return 'bool', None
            return 'bool', self._calcular(op, vi, vd)

        if op in OPS_LOGICOS:
            ok = (self._exigir(ti, 'bool', nodo.linea, f"'{op}' requiere booleanos")
                  & self._exigir(td, 'bool', nodo.linea, f"'{op}' requiere booleanos"))
            return 'bool', (self._calcular(op, vi, vd) if ok else None)

        self._error(nodo.linea, f"operador desconocido '{op}'")
        return DESCONOCIDO, None

    # ───────────────────────────────────────────────────────────
    # Auxiliares
    # ───────────────────────────────────────────────────────────
    def _exigir(self, tipo, esperado, linea, mensaje):
        """Reporta error si `tipo` no es el esperado. Un tipo desconocido
        (variable no declarada) no genera un segundo error."""
        if tipo == DESCONOCIDO or tipo == esperado:
            return tipo == esperado
        self._error(linea, f"{mensaje} (se recibió {tipo})")
        return False

    @staticmethod
    def _calcular(op, a, b):
        """Plegado de constantes: calcula el valor si ambos lados son
        conocidos en tiempo de compilación; si no, devuelve None."""
        if a is None or b is None:
            return None
        if op == '+':   return a + b
        if op == '-':   return a - b
        if op == '*':   return a * b
        if op == '/':   return a / b if b != 0 else None
        if op == '>':   return a > b
        if op == '<':   return a < b
        if op == '>=':  return a >= b
        if op == '<=':  return a <= b
        if op == '==':  return a == b
        if op == '!=':  return a != b
        if op == 'AND': return a and b
        if op == 'OR':  return a or b
        return None

    def _olvidar_valores(self, sentencias):
        """Marca como 'valor desconocido' toda variable asignada dentro de
        las sentencias (recursivo). La variable sigue declarada."""
        for s in sentencias:
            if isinstance(s, Asignar) and s.nombre in self.simbolos:
                self.simbolos[s.nombre]['valor'] = None
            elif isinstance(s, Si):
                self._olvidar_valores(s.entonces + s.sino)
            elif isinstance(s, Repetir):
                self._olvidar_valores(s.cuerpo)
            elif isinstance(s, Bloque):
                self._olvidar_valores(s.sentencias)

    def imprimir_tabla(self):
        """Para --debug: vuelca la tabla de símbolos."""
        print(f"   {'VARIABLE':<15} {'TIPO':<12} {'DECLARADA EN'}")
        for nombre, s in self.simbolos.items():
            print(f"   {nombre:<15} {s['tipo']:<12} línea {s['linea']}")


# ───────────────────────────────────────────────────────────────────
# Modo prueba directo:  python semantica.py archivo.dsl
# ───────────────────────────────────────────────────────────────────
if __name__ == '__main__':
    import sys
    from lexer import lexer, errores_lexicos
    from parser import parser, errores_sintacticos

    if len(sys.argv) < 2:
        print("Uso: python semantica.py <archivo.dsl>")
        sys.exit(1)

    try:
        with open(sys.argv[1], 'r', encoding='utf-8') as f:
            data = f.read()
    except FileNotFoundError:
        print(f"Error: no se encontró el archivo '{sys.argv[1]}'")
        sys.exit(1)

    ast = parser.parse(data, lexer=lexer)
    if errores_lexicos or errores_sintacticos:
        print("Hay errores léxicos/sintácticos; no se analiza la semántica.")
        sys.exit(1)

    analizador = AnalizadorSemantico()
    errores = analizador.analizar(ast)
    analizador.imprimir_tabla()
    if errores:
        print(f"\n❌ {len(errores)} error(es) semántico(s):")
        for e in errores:
            print(f"   {e}")
        sys.exit(1)
    print("\n✅ Sin errores semánticos.")
