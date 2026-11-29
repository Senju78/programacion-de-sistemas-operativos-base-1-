"""ErrorReporter: imprime errores con contexto de código y puntero (^)."""
from typing import List, Optional

from error_types import CompilerError


class ErrorReporter:

    @staticmethod
    def get_line(source_code: str, linea: int) -> str:
        """Devuelve el texto exacto de la línea `linea` (1-based) sin el salto."""
        lineas = source_code.split("\n")
        if 1 <= linea <= len(lineas):
            return lineas[linea - 1].rstrip("\r")
        return ""

    @staticmethod
    def build_pointer(texto_linea: str, columna: int, longitud: int = 1) -> str:
        """Construye la línea del puntero.

        Copia los tabuladores que existan antes de la columna para que el
        ^ quede alineado sin importar el ancho de tab de la terminal; el
        resto de caracteres se sustituye por espacios.
        """
        prefijo = "".join("\t" if ch == "\t" else " "
                          for ch in texto_linea[:max(0, columna - 1)])
        # Si la columna está más allá del texto (ej. fin de línea), rellenar
        faltan = (columna - 1) - len(texto_linea)
        if faltan > 0:
            prefijo += " " * faltan
        return prefijo + "^" * max(1, longitud)

    @staticmethod
    def format_error(error: CompilerError, source_code: Optional[str] = None) -> str:
        partes = [str(error)]
        if source_code is not None:
            texto = ErrorReporter.get_line(source_code, error.linea)
            margen = f"{error.linea:>4} | "
            partes.append(margen + texto)
            partes.append(" " * (len(margen) - 2) + "| "
                          + ErrorReporter.build_pointer(texto, error.columna,
                                                        error.longitud))
        if error.sugerencia:
            partes.append(f"     = sugerencia: {error.sugerencia}")
        return "\n".join(partes)

    @staticmethod
    def print_errors(errores: List[CompilerError], warnings: List[CompilerError],
                     source_code: Optional[str] = None) -> None:
        if not errores and not warnings:
            print("\nSin errores ni advertencias.")
            return
        if errores:
            print(f"\n=== ERRORES ({len(errores)}) ===")
            for e in errores:
                print(ErrorReporter.format_error(e, source_code))
                print()
        if warnings:
            print(f"=== ADVERTENCIAS ({len(warnings)}) ===")
            for w in warnings:
                print(ErrorReporter.format_error(w, source_code))
                print()
