"""Punto de entrada: prueba la integración Scanner + Token + TokenType."""
from Scanner import Scanner
from Token import Token
from TokenTypes import TokenType

CODIGO = """\
si (x >= 10) y (y != 3):
    z = [a + b, c * 2] % 4 ** 2;
fin_si
mientras (!listo) o (n <= 5) { n = n - 1 . } fin_mientras
para i == 0: fin_para
repetir fin_repetir  # comentario
"""

VALIDADORES = [
    "is_equal", "is_not_equal", "is_less", "is_greater", "is_less_equal",
    "is_greater_equal", "is_plus", "is_minus", "is_times", "is_divide",
    "is_modulo", "is_power", "is_and", "is_or", "is_not",
    "is_left_paren", "is_right_paren", "is_left_brace", "is_right_brace",
    "is_left_bracket", "is_right_bracket", "is_comma", "is_dot",
    "is_semicolon", "is_colon", "is_endif", "is_endwhile", "is_endfor",
    "is_endrepeat",
]


def main():
    tokens = Scanner(CODIGO).scan_tokens()
    for t in tokens:
        cats = [n for n in ("is_comparison", "is_arithmetic", "is_logical",
                            "is_delimiter", "is_grouping") if getattr(t, n)()]
        print(f"{t.line}:{t.column:<3} {t.type.name:<14} {t.lexeme!r:<12} {cats}")

    # Cada validador debe aceptar exactamente un TokenType
    errores = 0
    for nombre in VALIDADORES:
        aceptados = [tt for tt in TokenType
                     if getattr(Token(tt, ""), nombre)()]
        if len(aceptados) != 1:
            errores += 1
            print("ERROR", nombre, aceptados)
    # Palabras de cierre registradas y vinculadas
    for lex, tt in [("fin_si", TokenType.FIN_SI), ("fin_mientras", TokenType.FIN_MIENTRAS),
                    ("fin_para", TokenType.FIN_PARA), ("fin_repetir", TokenType.FIN_REPETIR)]:
        t = Scanner(lex).scan_tokens()[0]
        if t.type != tt:
            errores += 1
            print("ERROR cierre", lex, t)
    print(f"\n{len(VALIDADORES)} validadores + 4 cierres verificados, {errores} errores")


if __name__ == "__main__":
    main()
