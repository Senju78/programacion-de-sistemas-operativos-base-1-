"""Catálogo y estructuras de errores del compilador.

Define los niveles de error, las fases de compilación, las estructuras
ErrorCode / CompilerError y los diccionarios de códigos de error
léxicos, sintácticos y semánticos.
"""
from dataclasses import dataclass
from enum import Enum
from typing import Dict, Optional


class NivelError(Enum):
    """Severidad de un diagnóstico."""
    INFO = "INFO"
    ADVERTENCIA = "ADVERTENCIA"
    ERROR = "ERROR"
    FATAL = "FATAL"


class FaseError(Enum):
    """Fase del compilador en la que se detectó el diagnóstico."""
    LEXICA = "Léxica"
    SINTACTICA = "Sintáctica"
    SEMANTICA = "Semántica"


@dataclass(frozen=True)
class ErrorCode:
    """Entrada del catálogo: código, plantilla de mensaje, nivel y fase."""
    codigo: str
    mensaje: str            # plantilla con campos {nombre} para str.format
    nivel: NivelError
    fase: FaseError
    sugerencia: str = ""


@dataclass
class CompilerError:
    """Error concreto detectado en el código fuente."""
    code: ErrorCode
    mensaje: str
    linea: int
    columna: int
    posicion: int = 0
    longitud: int = 1       # cuántos caracteres subrayar con ^
    sugerencia: Optional[str] = None

    @property
    def nivel(self) -> NivelError:
        return self.code.nivel

    @property
    def fase(self) -> FaseError:
        return self.code.fase

    def __str__(self) -> str:
        return (f"[{self.code.codigo}] {self.nivel.value} {self.fase.value} "
                f"(línea {self.linea}, columna {self.columna}): {self.mensaje}")


# ---------------------------------------------------------------- Léxicos
ERRORES_LEXICOS: Dict[str, ErrorCode] = {
    "CARACTER_DESCONOCIDO": ErrorCode(
        "L001", "Carácter no reconocido {caracter!r}",
        NivelError.ERROR, FaseError.LEXICA,
        "Elimina el carácter o revisa que pertenezca al alfabeto del lenguaje."),
    "CADENA_SIN_TERMINAR": ErrorCode(
        "L002", "Cadena sin terminar: falta la comilla de cierre (\")",
        NivelError.ERROR, FaseError.LEXICA,
        "Agrega una comilla doble al final de la cadena."),
    "NUMERO_INVALIDO": ErrorCode(
        "L003", "Número mal formado {lexema!r}",
        NivelError.ERROR, FaseError.LEXICA,
        "Un número decimal debe llevar dígitos después del punto (ej. 3.14)."),
    "IDENTIFICADOR_LARGO": ErrorCode(
        "L004", "Identificador {lexema!r} excede {maximo} caracteres",
        NivelError.ADVERTENCIA, FaseError.LEXICA,
        "Usa un nombre más corto."),
    "CADENA_MULTILINEA": ErrorCode(
        "L005", "La cadena abarca varias líneas",
        NivelError.ADVERTENCIA, FaseError.LEXICA,
        "Cierra la cadena en la misma línea donde se abrió."),
    "DEMASIADOS_ERRORES": ErrorCode(
        "L999", "Se alcanzó el máximo de {maximo} errores; análisis detenido",
        NivelError.FATAL, FaseError.LEXICA),
}

# ------------------------------------------------------------- Sintácticos
ERRORES_SINTACTICOS: Dict[str, ErrorCode] = {
    "TOKEN_INESPERADO": ErrorCode(
        "S001", "Token inesperado {lexema!r}",
        NivelError.ERROR, FaseError.SINTACTICA),
    "SE_ESPERABA": ErrorCode(
        "S002", "Se esperaba {esperado} pero se encontró {lexema!r}",
        NivelError.ERROR, FaseError.SINTACTICA),
    "PARENTESIS_SIN_CERRAR": ErrorCode(
        "S003", "Paréntesis sin cerrar",
        NivelError.ERROR, FaseError.SINTACTICA,
        "Agrega ')' para cerrar la expresión."),
    "BLOQUE_SIN_CERRAR": ErrorCode(
        "S004", "Bloque '{bloque}' sin su palabra de cierre '{cierre}'",
        NivelError.ERROR, FaseError.SINTACTICA),
}

# -------------------------------------------------------------- Semánticos
ERRORES_SEMANTICOS: Dict[str, ErrorCode] = {
    "VARIABLE_NO_DECLARADA": ErrorCode(
        "M001", "La variable {nombre!r} no ha sido declarada",
        NivelError.ERROR, FaseError.SEMANTICA),
    "TIPOS_INCOMPATIBLES": ErrorCode(
        "M002", "Tipos incompatibles: {izq} y {der}",
        NivelError.ERROR, FaseError.SEMANTICA),
    "VARIABLE_NO_USADA": ErrorCode(
        "M003", "La variable {nombre!r} se declaró pero no se usa",
        NivelError.ADVERTENCIA, FaseError.SEMANTICA),
    "DIVISION_ENTRE_CERO": ErrorCode(
        "M004", "División entre cero",
        NivelError.ERROR, FaseError.SEMANTICA),
}

# Catálogo unificado para búsquedas por nombre
CATALOGO: Dict[str, ErrorCode] = {**ERRORES_LEXICOS, **ERRORES_SINTACTICOS,
                                  **ERRORES_SEMANTICOS}
