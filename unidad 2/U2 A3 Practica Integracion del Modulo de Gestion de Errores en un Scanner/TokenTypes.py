"""Catálogo de tokens (TokenType) del lenguaje."""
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
    NUMERO = auto()
    CADENA = auto()         # "texto"
    ASIGNACION = auto()     # =
    COMENTARIO = auto()
    EOF = auto()
