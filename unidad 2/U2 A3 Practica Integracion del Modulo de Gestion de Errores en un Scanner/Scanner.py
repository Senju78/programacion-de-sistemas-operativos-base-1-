"""Scanner (analizador léxico) integrado con el módulo de gestión de errores.

Cambio principal respecto a la U2 A2: ya no se lanza `SyntaxError` ante una
anomalía léxica; se reporta al `error_handler` inyectado y el escaneo continúa
(recuperación en modo pánico: se descarta el carácter problemático).
"""
from typing import List, Optional

from Token import Token
from TokenTypes import TokenType
from error_handler import ErrorHandler

# Palabras reservadas (incluye todas las de cierre) vinculadas a su TokenType
PALABRAS_RESERVADAS = {
    "si": TokenType.SI, "sino": TokenType.SINO,
    "mientras": TokenType.MIENTRAS, "para": TokenType.PARA,
    "repetir": TokenType.REPETIR,
    "fin_si": TokenType.FIN_SI, "fin_mientras": TokenType.FIN_MIENTRAS,
    "fin_para": TokenType.FIN_PARA, "fin_repetir": TokenType.FIN_REPETIR,
    "y": TokenType.Y, "o": TokenType.O, "no": TokenType.NO,
}

MAX_IDENTIFICADOR = 31


class Scanner:
    def __init__(self, fuente: str, error_handler: Optional[ErrorHandler] = None):
        self.fuente = fuente
        self.tokens: List[Token] = []
        self.inicio = 0          # índice donde empieza el lexema actual
        self.actual = 0          # índice del siguiente carácter a leer
        self.linea = 1
        self.columna = 1         # columna del siguiente carácter a leer
        self.linea_inicio = 1    # línea/columna donde empieza el lexema
        self.col_inicio = 1

        # Inyección del manejador de errores
        self.error_handler = error_handler if error_handler is not None else ErrorHandler()

    # ----------------------------------------------------------- utilidades
    def is_at_end(self) -> bool:
        return self.actual >= len(self.fuente)

    def advance(self) -> str:
        c = self.fuente[self.actual]
        self.actual += 1
        self.columna += 1
        return c

    def peek(self, n: int = 0) -> str:
        i = self.actual + n
        return self.fuente[i] if i < len(self.fuente) else "\0"

    def match(self, esperado: str) -> bool:
        if self.is_at_end() or self.fuente[self.actual] != esperado:
            return False
        self.advance()
        return True

    def add_token(self, tipo: TokenType, literal=None) -> None:
        lexema = self.fuente[self.inicio:self.actual]
        self.tokens.append(Token(tipo, lexema, self.linea_inicio, self.col_inicio,
                                 literal, self.inicio))

    def nueva_linea(self) -> None:
        self.linea += 1
        self.columna = 1

    # ------------------------------------------------------------- escaneo
    def scan_tokens(self) -> List[Token]:
        while not self.is_at_end():
            self.inicio = self.actual
            self.linea_inicio = self.linea
            self.col_inicio = self.columna
            self.scan_token()
        self.tokens.append(Token(TokenType.EOF, "", self.linea, self.columna,
                                 None, self.actual))
        return self.tokens

    def scan_token(self) -> None:
        c = self.advance()

        if c == '(': self.add_token(TokenType.PAREN_IZQ)
        elif c == ')': self.add_token(TokenType.PAREN_DER)
        elif c == '{': self.add_token(TokenType.LLAVE_IZQ)
        elif c == '}': self.add_token(TokenType.LLAVE_DER)
        elif c == '[': self.add_token(TokenType.CORCHETE_IZQ)
        elif c == ']': self.add_token(TokenType.CORCHETE_DER)
        elif c == ',': self.add_token(TokenType.COMA)
        elif c == '.': self.add_token(TokenType.PUNTO)
        elif c == ';': self.add_token(TokenType.PUNTO_COMA)
        elif c == ':': self.add_token(TokenType.DOS_PUNTOS)
        elif c == '=':
            self.add_token(TokenType.IGUAL_IGUAL if self.match('=') else TokenType.ASIGNACION)
        elif c == '!':
            self.add_token(TokenType.DIFERENTE if self.match('=') else TokenType.NO)
        elif c == '<':
            self.add_token(TokenType.MENOR_IGUAL if self.match('=') else TokenType.MENOR)
        elif c == '>':
            self.add_token(TokenType.MAYOR_IGUAL if self.match('=') else TokenType.MAYOR)
        elif c == '+': self.add_token(TokenType.MAS)
        elif c == '-': self.add_token(TokenType.MENOS)
        elif c == '*':
            self.add_token(TokenType.POTENCIA if self.match('*') else TokenType.POR)
        elif c == '/': self.add_token(TokenType.DIVISION)
        elif c == '%': self.add_token(TokenType.MODULO)
        elif c == '#':
            self.comment()
        elif c in ' \t\r':
            pass
        elif c == '\n':
            self.nueva_linea()
        elif c == '"':
            self.string()
        elif c.isdigit():
            self.number()
        elif c.isalpha() or c == '_':
            self.identifier()
        else:
            # En lugar de lanzar una excepción, se reporta al error_handler
            self.error_handler.report_unknown_char(c, self.linea_inicio,
                                                   self.col_inicio, self.inicio)

    # ------------------------------------------------------ lexemas largos
    def comment(self) -> None:
        while self.peek() != '\n' and not self.is_at_end():
            self.advance()
        self.add_token(TokenType.COMENTARIO)

    def string(self) -> None:
        # 1. Capturar la posición exacta de la comilla de apertura (")
        linea_inicio = self.linea_inicio
        col_inicio = self.col_inicio
        pos_inicio = self.inicio
        multilinea = False

        while self.peek() != '"' and not self.is_at_end():
            if self.peek() == '\n':
                multilinea = True
                self.advance()
                self.nueva_linea()
            else:
                self.advance()

        if self.is_at_end():
            # Se reporta la línea y columna donde se abrió la cadena
            self.error_handler.report_unterminated_string(
                linea=linea_inicio,
                columna=col_inicio,
                posicion=pos_inicio,
            )
            return

        self.advance()  # comilla de cierre
        if multilinea:
            self.error_handler.report_multiline_string(linea_inicio, col_inicio, pos_inicio)
        valor = self.fuente[self.inicio + 1:self.actual - 1]
        self.add_token(TokenType.CADENA, valor)

    def number(self) -> None:
        while self.peek().isdigit():
            self.advance()

        if self.peek() == '.' and self.peek(1).isdigit():
            self.advance()
            while self.peek().isdigit():
                self.advance()
        elif self.peek() == '.' and not self.peek(1).isdigit() and self.peek(1) != '.':
            # "12." -> número mal formado; se consume el punto y se reporta
            if self.peek(1).isalpha() or self.peek(1) in ' \t\r\n\0;,)]}':
                self.advance()
                lexema = self.fuente[self.inicio:self.actual]
                self.error_handler.report_invalid_number(
                    lexema, self.linea_inicio, self.col_inicio, self.inicio)
                return

        # Dígitos pegados a letras, ej. 9abc
        if self.peek().isalpha() or self.peek() == '_':
            while self.peek().isalnum() or self.peek() == '_':
                self.advance()
            lexema = self.fuente[self.inicio:self.actual]
            self.error_handler.report_invalid_number(
                lexema, self.linea_inicio, self.col_inicio, self.inicio)
            return

        lexema = self.fuente[self.inicio:self.actual]
        self.add_token(TokenType.NUMERO, float(lexema) if '.' in lexema else int(lexema))

    def identifier(self) -> None:
        while self.peek().isalnum() or self.peek() == '_':
            self.advance()
        texto = self.fuente[self.inicio:self.actual]
        if len(texto) > MAX_IDENTIFICADOR:
            self.error_handler.report_long_identifier(
                texto, MAX_IDENTIFICADOR, self.linea_inicio, self.col_inicio, self.inicio)
        self.add_token(PALABRAS_RESERVADAS.get(texto.lower(), TokenType.ID))
