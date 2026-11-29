"""ErrorHandler: almacena errores y advertencias del compilador.

En lugar de lanzar excepciones de Python, las fases del compilador
reportan aquí cada anomalía como un CompilerError estructurado.
"""
from typing import List

from error_types import (CATALOGO, CompilerError, ErrorCode, NivelError)


class FatalCompilerError(Exception):
    """Única excepción del módulo: detiene el análisis ante un error fatal."""

    def __init__(self, error: CompilerError):
        super().__init__(str(error))
        self.error = error


class ErrorHandler:
    def __init__(self, max_errores: int = 50):
        self.errores: List[CompilerError] = []
        self.warnings: List[CompilerError] = []
        self.max_errores = max_errores
        self.fatal = False                    # bandera de error fatal

    # ------------------------------------------------ banderas de estado
    @property
    def has_errores(self) -> bool:
        return len(self.errores) > 0

    @property
    def has_warnings(self) -> bool:
        return len(self.warnings) > 0

    @property
    def total(self) -> int:
        return len(self.errores) + len(self.warnings)

    def reset(self) -> None:
        self.errores.clear()
        self.warnings.clear()
        self.fatal = False

    # ------------------------------------------------ reporte genérico
    def report(self, clave_o_code, linea: int, columna: int, posicion: int = 0,
               longitud: int = 1, **datos) -> CompilerError:
        """Registra un error a partir de su clave en el catálogo (o un ErrorCode).

        `datos` rellena la plantilla del mensaje, ej. caracter='@'.
        """
        code: ErrorCode = (clave_o_code if isinstance(clave_o_code, ErrorCode)
                           else CATALOGO[clave_o_code])
        error = CompilerError(
            code=code,
            mensaje=code.mensaje.format(**datos),
            linea=linea,
            columna=columna,
            posicion=posicion,
            longitud=max(1, longitud),
            sugerencia=code.sugerencia or None,
        )

        if code.nivel in (NivelError.ADVERTENCIA, NivelError.INFO):
            self.warnings.append(error)
        else:
            self.errores.append(error)

        if code.nivel == NivelError.FATAL:
            self.fatal = True
            raise FatalCompilerError(error)

        # Mecanismo de error fatal por exceso de errores
        if len(self.errores) >= self.max_errores:
            self.report("DEMASIADOS_ERRORES", linea, columna, posicion,
                        maximo=self.max_errores)
        return error

    # ------------------------------------------------ utilitarios léxicos
    def report_unknown_char(self, caracter: str, linea: int, columna: int,
                            posicion: int = 0) -> CompilerError:
        return self.report("CARACTER_DESCONOCIDO", linea, columna, posicion,
                           caracter=caracter)

    def report_unterminated_string(self, linea: int, columna: int,
                                   posicion: int = 0) -> CompilerError:
        return self.report("CADENA_SIN_TERMINAR", linea, columna, posicion)

    def report_invalid_number(self, lexema: str, linea: int, columna: int,
                              posicion: int = 0) -> CompilerError:
        return self.report("NUMERO_INVALIDO", linea, columna, posicion,
                           longitud=len(lexema), lexema=lexema)

    def report_long_identifier(self, lexema: str, maximo: int, linea: int,
                               columna: int, posicion: int = 0) -> CompilerError:
        return self.report("IDENTIFICADOR_LARGO", linea, columna, posicion,
                           longitud=len(lexema), lexema=lexema, maximo=maximo)

    def report_multiline_string(self, linea: int, columna: int,
                                posicion: int = 0) -> CompilerError:
        return self.report("CADENA_MULTILINEA", linea, columna, posicion)

    # ------------------------------------------------ resumen
    def summary(self) -> str:
        return f"{len(self.errores)} error(es), {len(self.warnings)} advertencia(s)"
