"""U2 A2: Práctica Extensión de Validadores Léxicos en Token.

Clase Token con métodos auxiliares de validación (is_*): uno por cada
operador de comparación, aritmético y lógico, y uno por cada símbolo
delimitador y de agrupación. Se conservan los validadores de clase
(is_delimiter, is_grouping, is_if, is_while, is_end*, ...).
"""
from enum import Enum, auto


class TokenType(Enum):
    # Comparación
    IGUAL_IGUAL = auto()    # ==
    DIFERENTE = auto()      # !=
    MENOR = auto()          # <
    MAYOR = auto()          # >
    MENOR_IGUAL = auto()    # <=
    MAYOR_IGUAL = auto()    # >=
    # Aritméticos
    MAS = auto()            # +
    MENOS = auto()          # -
    POR = auto()            # *
    DIVISION = auto()       # /
    MODULO = auto()         # %
    POTENCIA = auto()       # **
    # Lógicos
    Y = auto()              # y
    O = auto()              # o
    NO = auto()             # no
    # Delimitadores
    DOS_PUNTOS = auto()
    COMA = auto()
    PUNTO = auto()
    PUNTO_COMA = auto()
    # Agrupación
    CORCHETE_IZQ = auto()
    CORCHETE_DER = auto()
    PAREN_IZQ = auto()
    PAREN_DER = auto()
    LLAVE_IZQ = auto()
    LLAVE_DER = auto()
    # Palabras reservadas y otros
    SI = auto()
    SINO = auto()
    MIENTRAS = auto()
    PARA = auto()
    REPETIR = auto()
    FIN_SI = auto()
    FIN_MIENTRAS = auto()
    FIN_PARA = auto()
    FIN_REPETIR = auto()
    COLOR = auto()
    DIRECCION = auto()
    ID = auto()
    COMENTARIO = auto()
    EOF = auto()


class Token:
    def __init__(self, type, lexeme="", line=1, column=1):
        self.type = type
        self.lexeme = lexeme
        self.line = line
        self.column = column

    def __repr__(self):
        return f"Token({self.type.name}, {self.lexeme!r}, {self.line}:{self.column})"

    # --- Base ---
    def is_type(self, token_type) -> bool:
        return self.type == token_type

    def matches(self, token_type, lexeme) -> bool:
        return self.type == token_type and self.lexeme.lower() == lexeme

    # --- Operadores de comparación (uno por operador) ---
    def is_equal(self) -> bool:
        return self.is_type(TokenType.IGUAL_IGUAL)

    def is_not_equal(self) -> bool:
        return self.is_type(TokenType.DIFERENTE)

    def is_less(self) -> bool:
        return self.is_type(TokenType.MENOR)

    def is_greater(self) -> bool:
        return self.is_type(TokenType.MAYOR)

    def is_less_equal(self) -> bool:
        return self.is_type(TokenType.MENOR_IGUAL)

    def is_greater_equal(self) -> bool:
        return self.is_type(TokenType.MAYOR_IGUAL)

    def is_comparison(self) -> bool:
        return (self.is_equal() or self.is_not_equal() or self.is_less()
                or self.is_greater() or self.is_less_equal()
                or self.is_greater_equal())

    # --- Operadores aritméticos (uno por operador) ---
    def is_plus(self) -> bool:
        return self.is_type(TokenType.MAS)

    def is_minus(self) -> bool:
        return self.is_type(TokenType.MENOS)

    def is_times(self) -> bool:
        return self.is_type(TokenType.POR)

    def is_divide(self) -> bool:
        return self.is_type(TokenType.DIVISION)

    def is_modulo(self) -> bool:
        return self.is_type(TokenType.MODULO)

    def is_power(self) -> bool:
        return self.is_type(TokenType.POTENCIA)

    def is_arithmetic(self) -> bool:
        return (self.is_plus() or self.is_minus() or self.is_times()
                or self.is_divide() or self.is_modulo() or self.is_power())

    # --- Operadores lógicos (uno por operador) ---
    def is_and(self) -> bool:
        return self.matches(TokenType.Y, "y")

    def is_or(self) -> bool:
        return self.matches(TokenType.O, "o")

    def is_not(self) -> bool:
        return self.matches(TokenType.NO, "no")

    def is_logical(self) -> bool:
        return self.is_and() or self.is_or() or self.is_not()

    # --- Símbolos delimitadores (uno por símbolo) ---
    def is_colon(self) -> bool:
        return self.is_type(TokenType.DOS_PUNTOS)

    def is_comma(self) -> bool:
        return self.is_type(TokenType.COMA)

    def is_dot(self) -> bool:
        return self.is_type(TokenType.PUNTO)

    def is_semicolon(self) -> bool:
        return self.is_type(TokenType.PUNTO_COMA)

    def is_delimiter(self) -> bool:
        return self.type in [
            TokenType.DOS_PUNTOS,
            TokenType.COMA,
            TokenType.PUNTO,
            TokenType.PUNTO_COMA,
        ]

    # --- Símbolos de agrupación (uno por símbolo) ---
    def is_left_bracket(self) -> bool:
        return self.is_type(TokenType.CORCHETE_IZQ)

    def is_right_bracket(self) -> bool:
        return self.is_type(TokenType.CORCHETE_DER)

    def is_left_paren(self) -> bool:
        return self.is_type(TokenType.PAREN_IZQ)

    def is_right_paren(self) -> bool:
        return self.is_type(TokenType.PAREN_DER)

    def is_left_brace(self) -> bool:
        return self.is_type(TokenType.LLAVE_IZQ)

    def is_right_brace(self) -> bool:
        return self.is_type(TokenType.LLAVE_DER)

    def is_grouping(self) -> bool:
        return self.type in [
            TokenType.CORCHETE_IZQ,
            TokenType.CORCHETE_DER,
            TokenType.PAREN_IZQ,
            TokenType.PAREN_DER,
            TokenType.LLAVE_IZQ,
            TokenType.LLAVE_DER,
        ]

    # --- Otros validadores de la clase ---
    def is_color(self) -> bool:
        return self.is_type(TokenType.COLOR)

    def is_direction(self) -> bool:
        return self.is_type(TokenType.DIRECCION)

    def is_identifier(self) -> bool:
        return self.is_type(TokenType.ID)

    def is_eof(self) -> bool:
        return self.is_type(TokenType.EOF)

    def is_comment(self) -> bool:
        return self.is_type(TokenType.COMENTARIO)

    # Métodos adicionales para estructuras de control específicas
    def is_if(self) -> bool:
        return self.matches(TokenType.SI, "si")

    def is_else(self) -> bool:
        return self.matches(TokenType.SINO, "sino")

    def is_while(self) -> bool:
        return self.matches(TokenType.MIENTRAS, "mientras")

    def is_for(self) -> bool:
        return self.matches(TokenType.PARA, "para")

    def is_repeat(self) -> bool:
        return self.matches(TokenType.REPETIR, "repetir")

    def is_endif(self) -> bool:
        return self.matches(TokenType.FIN_SI, "fin_si")

    def is_endwhile(self) -> bool:
        return self.matches(TokenType.FIN_MIENTRAS, "fin_mientras")

    def is_endfor(self) -> bool:
        return self.matches(TokenType.FIN_PARA, "fin_para")

    def is_endrepeat(self) -> bool:
        return self.matches(TokenType.FIN_REPETIR, "fin_repetir")


if __name__ == "__main__":
    # Prueba: cada validador debe ser verdadero solo para su propio token.
    pruebas = {
        "is_equal": (TokenType.IGUAL_IGUAL, "=="),
        "is_not_equal": (TokenType.DIFERENTE, "!="),
        "is_less": (TokenType.MENOR, "<"),
        "is_greater": (TokenType.MAYOR, ">"),
        "is_less_equal": (TokenType.MENOR_IGUAL, "<="),
        "is_greater_equal": (TokenType.MAYOR_IGUAL, ">="),
        "is_plus": (TokenType.MAS, "+"),
        "is_minus": (TokenType.MENOS, "-"),
        "is_times": (TokenType.POR, "*"),
        "is_divide": (TokenType.DIVISION, "/"),
        "is_modulo": (TokenType.MODULO, "%"),
        "is_power": (TokenType.POTENCIA, "**"),
        "is_and": (TokenType.Y, "y"),
        "is_or": (TokenType.O, "o"),
        "is_not": (TokenType.NO, "no"),
        "is_colon": (TokenType.DOS_PUNTOS, ":"),
        "is_comma": (TokenType.COMA, ","),
        "is_dot": (TokenType.PUNTO, "."),
        "is_semicolon": (TokenType.PUNTO_COMA, ";"),
        "is_left_bracket": (TokenType.CORCHETE_IZQ, "["),
        "is_right_bracket": (TokenType.CORCHETE_DER, "]"),
        "is_left_paren": (TokenType.PAREN_IZQ, "("),
        "is_right_paren": (TokenType.PAREN_DER, ")"),
        "is_left_brace": (TokenType.LLAVE_IZQ, "{"),
        "is_right_brace": (TokenType.LLAVE_DER, "}"),
    }
    grupos = {
        "is_comparison": ["is_equal", "is_not_equal", "is_less", "is_greater",
                          "is_less_equal", "is_greater_equal"],
        "is_arithmetic": ["is_plus", "is_minus", "is_times", "is_divide",
                          "is_modulo", "is_power"],
        "is_logical": ["is_and", "is_or", "is_not"],
        "is_delimiter": ["is_colon", "is_comma", "is_dot", "is_semicolon"],
        "is_grouping": ["is_left_bracket", "is_right_bracket", "is_left_paren",
                        "is_right_paren", "is_left_brace", "is_right_brace"],
    }
    errores = 0
    for nombre, (tipo, lexema) in pruebas.items():
        tok = Token(tipo, lexema)
        for otro in pruebas:
            esperado = otro == nombre
            if getattr(tok, otro)() != esperado:
                errores += 1
                print(f"ERROR: {tok} -> {otro}() devolvió {not esperado}")
        for grupo, miembros in grupos.items():
            if getattr(tok, grupo)() != (nombre in miembros):
                errores += 1
                print(f"ERROR: {tok} -> {grupo}()")
    print(f"{len(pruebas)} validadores probados, {errores} errores")
    for nombre, (tipo, lexema) in list(pruebas.items())[:3]:
        print(Token(tipo, lexema), "->", nombre, "=", getattr(Token(tipo, lexema), nombre)())
    print(Token(TokenType.FIN_SI, "FIN_SI").is_endif(), Token(TokenType.SI, "si").is_if())
