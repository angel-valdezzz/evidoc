# API Python

Usa Python si necesitas integrar EviDoc desde un framework propio, un script o una tarea de CI/CD. La API permite capturar resultados y construir reportes sin ejecutar un comando externo.

## Capturar una prueba

```python title="evidencia.py" hl_lines="4 7 9 10" linenums="1"
from pathlib import Path
from evidoc.api import EvidocAPI

api = EvidocAPI(root_dir="output/evidoc/metadata")
file = Path("solicitud.txt")
file.write_text("Folio QA-001", encoding="utf-8")
api.start_test("TC036", full_name="Solicitud.TC036")
api.log_step("Solicitud registrada", "PASS")
api.attach_file(file, "Folio de la solicitud")
result = api.end_test("PASS", 1.2)
print(result)
```

`full_name` identifica la prueba entre ejecuciones. `end_test` guarda su resultado y devuelve la ruta como texto o `None` si no pudo terminar la captura. La duración se expresa en segundos.

### Opciones de captura

=== "Bytes PNG"

    ```python title="Registrar una imagen ya capturada" hl_lines="3-8"
    from pathlib import Path
    png_bytes = Path("captura.png").read_bytes()
    artifact_id = api.capture_image(
        png_bytes,
        title="Solicitud registrada",
        status="PASS",
        description="Folio visible",
    )
    ```

    `capture_image` también acepta `capture="page"`, `orientation=None` y el estado de la captura.

=== "Selenium / driver"

    ```python title="Capturar con un driver activo"
    artifact_id = api.capture_screenshot(
        driver,
        title="Solicitud registrada",
        description="Folio visible",
    )
    ```

    Utiliza un controlador que exponga una operación compatible de captura. Si tienes un elemento, pásalo en `element=element`.

=== "Logs"

    ```python
    api.log_step("Validar folio", "PASS")
    api.log_info("Folio QA-001")
    api.log_warning("Respuesta lenta")
    api.log_error("Incidencia registrada")
    ```

    Los mensajes se asocian al último paso.

!!! note "Contexto activo"
    Inicia la prueba antes de llamar a estas funciones y termínala al finalizar. La API registra advertencias si no tiene contexto activo; consulta `api.warnings`.

### EvidocAPI: parámetros

| Parámetro | Uso |
| --- | --- |
| `root_dir` | Origen donde se guardan los intentos. Predeterminado `./results`; usa una ruta explícita para que coincida con `build`. |
| `storage` | `"file"` o `"base64"`. |
| `application`, `project`, `environment` | Contexto de la prueba y encabezado. |
| `requirement`, `brand` | Información adicional opcional. |
| `result_schema_path`, `warning_sink` | Esquema o receptor de advertencias personalizado; opcionales. |

## Construir reportes

```python title="Generar PDF y DOCX" hl_lines="3-8" linenums="1"
from evidoc import build

reports = build(
    input_dir="output/evidoc/metadata",
    output_dir="output/evidoc/reports",
    formats=["pdf", "docx"],
    exclude_status=["SKIP"],
)
for path in reports:
    print(path)
```

| Parámetro | Uso |
| --- | --- |
| `input_dir` / `output_dir` | Directorios de metadatos y de reportes. |
| `formats` | Lista o tupla con `"pdf"`, `"docx"` o ambos. |
| `exclude_status` | Estado, cadena separada por comas, lista o tupla de estados. |
| `defects` | Secuencia de claves o asignaciones `Nombre=BUG-123`. |
| `config_path` | Ruta de un TOML o JSON concreto. |

Devuelve una lista de objetos `Path`; además, escribe el manifiesto si el origen existe. Los valores omitidos pueden venir del archivo de configuración. 

=== "Un defecto"

    ```python
    reports = build(
        input_dir="output/evidoc/metadata",
        defects=["BUG-123"],
    )
    ```

    Solo si queda un caso seleccionado.

=== "Varios casos"

    ```python
    reports = build(
        input_dir="output/evidoc/metadata",
        defects=["TC036=BUG-123", "TC037=BUG-456"],
    )
    ```

    Deben corresponder a nombres de casos inequívocos.

## Combinar resultados

Si todos los intentos comparten el mismo origen, llama directamente a `build()`. Si necesitas combinar directorios diferentes, usa `merge()`.

```python title="Índice de resultados"
from evidoc import build, merge

index = merge(
    ["output/primera/metadata", "output/segunda/metadata"],
    "output/final/metadata",
)
reports = build(input_dir=index.parent, output_dir="output/final/reports")
```

`merge()` retorna la ruta de `merged-results.json`. Conserva las carpetas originales porque el índice no copia archivos.

[Configuración](../primeros-pasos/configuracion-basica.md){ .md-button }
[Comportamiento de las reejecuciones](reportes-y-salidas.md){ .md-button }
