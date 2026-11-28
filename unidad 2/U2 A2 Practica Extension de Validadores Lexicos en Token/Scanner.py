"""Scanner: motor de escaneo que produce objetos Token."""
from Token import Token
from TokenTypes import TokenType

# Palabras reservadas (incluye todas las de cierre) vinculadas a su TokenType
PALABRAS_RESERVADAS = {
    "si": TokenType.SI, "sino": TokenType.SINO,
    "mientras": TokenType.MIENTRAS, "para": TokenType.PARA,
    "repetir": TokenType.REPETIR,
    "fin_si": TokenType.FIN_SI, "fin_mientras": TokenType.FIN_MIENTRAS,
    "fin_para": TokenType.FIN_PARA, "fin_repetir": TokenType.FIN_REPETIR,
    "y": TokenType.Y, "o": TokenType.O, "no": TokenType.NO,
}

# Símbolos de dos caracteres primero, luego de uno
DOBLES = {"==": TokenType.IGUAL_IGUAL, "!=": TokenType.DIFERENTE,
          "<=": TokenType.MENOR_IGUAL, ">=": TokenType.MAYOR_IGUAL,
          "**": TokenType.POTENCIA}
SIMPLES = {"<": TokenType.MENOR, ">": TokenType.MAYOR,
           "+": TokenType.MAS, "-": TokenType.MENOS, "*": TokenType.POR,
           "/": TokenType.DIVISION, "%": TokenType.MODULO,
           "!": TokenType.NO, "=": TokenType.ASIGNACION,
           ":": TokenType.DOS_PUNTOS, ",": TokenType.COMA,
           ".": TokenType.PUNTO, ";": TokenType.PUNTO_COMA,
           "[": TokenType.CORCHETE_IZQ, "]": TokenType.CORCHETE_DER,
           "(": TokenType.PAREN_IZQ, ")": TokenType.PAREN_DER,
           "{": TokenType.LLAVE_IZQ, "}": TokenType.LLAVE_DER}


class Scanner:
    def __init__(self, source: str):
        self.source = source
        self.pos = 0
        self.line = 1
        self.col = 1

    def _peek(self, n=0):
        i = self.pos + n
        return self.source[i] if i < len(self.source) else ""

    def _advance(self):
        c = self.source[self.pos]
        self.pos += 1
        if c == "\n":
            self.line += 1
            self.col = 1
        else:
            self.col += 1
        return c

    def scan_tokens(self):
        tokens = []
        while self.pos < len(self.source):
            c = self._peek()
            if c.isspace():
                self._advance()
                continue
            line, col = self.line, self.col
            if c == "#":                      # comentario hasta fin de línea
                txt = ""
                while self._peek() and self._peek() != "\n":
                    txt += self._advance()
                tokens.append(Token(TokenType.COMENTARIO, txt, line, col))
            elif c.isalpha() or c == "_":     # identificador / palabra reservada
                txt = ""
                while self._peek().isalnum() or self._peek() == "_":
                    txt += self._advance()
                tipo = PALABRAS_RESERVADAS.get(txt.lower(), TokenType.ID)
                tokens.append(Token(tipo, txt, line, col))
            elif c.isdigit():                 # número entero o decimal
                txt = ""
                while self._peek().isdigit():
                    txt += self._advance()
                if self._peek() == "." and self._peek(1).isdigit():
                    txt += self._advance()
                    while self._peek().isdigit():
                        txt += self._advance()
                tokens.append(Token(TokenType.NUMERO, txt, line, col))
            elif c + self._peek(1) in DOBLES:
                txt = self._advance() + self._advance()
                tokens.append(Token(DOBLES[txt], txt, line, col))
            elif c in SIMPLES:
                tokens.append(Token(SIMPLES[self._advance()], c, line, col))
            else:
                raise SyntaxError(f"Carácter no reconocido {c!r} en {line}:{col}")
        tokens.append(Token(TokenType.EOF, "", self.line, self.col))
        return tokens
