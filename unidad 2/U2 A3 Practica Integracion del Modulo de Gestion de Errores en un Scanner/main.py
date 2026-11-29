"""Punto de entrada: Scanner + ErrorHandler + ErrorReporter (U2 A3)."""
import sys

from Scanner import Scanner
from error_handler import ErrorHandler, FatalCompilerError
from error_reporter import ErrorReporter

# Código de prueba con errores léxicos intencionales:
#   línea 2: '@' carácter desconocido (después de un tabulador)
#   línea 4: '12.' número mal formado y '$' desconocido
#   línea 5: identificador demasiado largo (advertencia)
#   línea 7: cadena sin cerrar
CODIGO = (
    'si (x >= 10) y (y != 3):\n'
    '\tz = [a + b, c * 2] % 4 ** 2 @ 1;\n'
    'fin_si\n'
    'mientras (n <= 12.) o $listo { n = n - 1 } fin_mientras\n'
    'identificador_extremadamente_largo_de_prueba = "hola"\n'
    'repetir fin_repetir  # comentario\n'
    'mensaje = "texto sin cerrar\n'
)


def main(code: str = CODIGO) -> int:
    print("--- INICIANDO ANÁLISIS LÉXICO ---")

    # 1. Instanciar el manejador de errores
    error_handler = ErrorHandler()

    # 2. Instanciar el Scanner pasando (inyectando) el error_handler
    scanner = Scanner(code, error_handler)

    # 3. Escanear tokens (el único corte abrupto posible es un error fatal)
    try:
        tokens = scanner.scan_tokens()
    except FatalCompilerError:
        tokens = scanner.tokens

    # 4. Mostrar tokens reconocidos
    print("\n=== TOKENS GENERADOS ===")
    for token in tokens:
        print(token)

    # 5. Imprimir errores y advertencias formateados con contexto de código
    ErrorReporter.print_errors(
        error_handler.errores,
        error_handler.warnings,
        source_code=code,
    )

    # 6. Resumen de estado y validación final
    print(f"Resumen: {error_handler.summary()}")
    if error_handler.has_errores:
        print("\n[X] El análisis léxico encontró errores. La ejecución posterior se ha detenido.")
        return 1
    print("\n[OK] Análisis léxico completado sin errores.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
