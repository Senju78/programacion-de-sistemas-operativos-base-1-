# U2 A3: Práctica Integración del Módulo de Gestión de Errores en un Scanner

Analizador léxico (sesión del 28 de septiembre) integrado con un módulo de gestión de errores.

| Archivo | Contenido |
|---|---|
| `error_types.py` | `NivelError`, `FaseError`, `ErrorCode`, `CompilerError` y catálogos de errores léxicos, sintácticos y semánticos |
| `error_handler.py` | `ErrorHandler`: listas de errores/advertencias, banderas `has_errores`/`has_warnings`, error fatal y métodos `report`, `report_unknown_char`, `report_unterminated_string`, etc. |
| `error_reporter.py` | `ErrorReporter`: extrae la línea del código, preserva tabuladores y coloca el puntero `^` en la columna exacta |
| `Scanner.py` | Scanner que reporta al `error_handler` inyectado en lugar de lanzar excepciones |
| `Token.py`, `TokenTypes.py` | Token (con literal y posición) y catálogo de tipos (se agrega `CADENA`) |
| `main.py` | Flujo completo: handler → Scanner → tokens → reporte con contexto → validación final |

## Ejecución
```
python main.py
```
El código de prueba incluye errores intencionales (`@`, `$`, `12.`, cadena sin cerrar e identificador largo).
