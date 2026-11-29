"""Clase Token con métodos auxiliares de validación (U2 A3: agrega literal y posición)."""
from TokenTypes import TokenType


class Token:
    def __init__(self, type, lexeme="", line=1, column=1, literal=None, position=0):
        self.type = type
        self.lexeme = lexeme
        self.line = line
        self.column = column
        self.literal = literal      # valor interpretado (número o texto de la cadena)
        self.position = position    # índice absoluto en el código fuente

    def __repr__(self):
        lit = f", lit={self.literal!r}" if self.literal is not None else ""
        return f"Token({self.type.name}, {self.lexeme!r}, {self.line}:{self.column}{lit})"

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
        return self.is_type(TokenType.Y)

    def is_or(self) -> bool:
        return self.is_type(TokenType.O)

    def is_not(self) -> bool:
        return self.is_type(TokenType.NO)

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

    def is_string(self) -> bool:
        return self.is_type(TokenType.CADENA)

    def is_number(self) -> bool:
        return self.is_type(TokenType.NUMERO)

    # Métodos adicionales para estructuras de control específicas
    def is_if(self) -> bool:
        return self.is_type(TokenType.SI)

    def is_else(self) -> bool:
        return self.is_type(TokenType.SINO)

    def is_while(self) -> bool:
        return self.is_type(TokenType.MIENTRAS)

    def is_for(self) -> bool:
        return self.is_type(TokenType.PARA)

    def is_repeat(self) -> bool:
        return self.is_type(TokenType.REPETIR)

    # --- Palabras clave de cierre ---
    def is_endif(self) -> bool:
        return self.is_type(TokenType.FIN_SI)

    def is_endwhile(self) -> bool:
        return self.is_type(TokenType.FIN_MIENTRAS)

    def is_endfor(self) -> bool:
        return self.is_type(TokenType.FIN_PARA)

    def is_endrepeat(self) -> bool:
        return self.is_type(TokenType.FIN_REPETIR)
