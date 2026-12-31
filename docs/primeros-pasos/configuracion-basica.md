# Configuración

Guarda las rutas, los formatos y los datos que aparecerán en los reportes. Crea el archivo en el directorio desde el que ejecutas las pruebas.

## Archivo de configuración

=== "TOML"

    ```toml title="evidoc.toml" hl_lines="2 3 4"
    # Carpetas y formatos
    metadata_dir = "output/evidoc/metadata" # (1)!
    output_dir = "output/evidoc/reports" # (2)!
    formats = ["pdf", "docx"]

    # Capturas
    storage = "file"

    # Datos del encabezado
    application = "Portal de pruebas"
    project = "Proyecto QA"
    environment = "QA"
    requirement = "REQ-001"
    brand = "Mi equipo"
    exclude_status = ["SKIP"]
    ```

    1. El listener guarda aquí los resultados. `build` lee esa misma carpeta.
    2. Aquí se generan los documentos y el manifiesto.

=== "JSON"

    ```json title="evidoc.json" hl_lines="2-4"
    {
      "metadata_dir": "output/evidoc/metadata",
      "output_dir": "output/evidoc/reports",
      "formats": ["pdf", "docx"],
      "storage": "file",
      "application": "Portal de pruebas",
      "project": "Proyecto QA",
      "environment": "QA",
      "requirement": "REQ-001",
      "brand": "Mi equipo",
      "exclude_status": ["SKIP"]
    }
    ```

Si hay ambos archivos, EviDoc busca `evidoc.toml` antes de `evidoc.json`. Las rutas se resuelven desde el directorio de trabajo.

## :material-folder-outline: Rutas y formatos

| Clave | Valor habitual | Qué controla |
| --- | --- | --- |
| `metadata_dir` | `output/evidoc/metadata` | Origen de resultados utilizado por el listener y por `build`. |
| `output_dir` | `output/evidoc/reports` | Destino de documentos y manifiesto. |
| `formats` | `["pdf", "docx"]` | Uno o ambos formatos. Si no lo defines, se genera PDF. |
| `exclude_status` | `["SKIP"]` | Estados que no se incluyen en los documentos ni el manifiesto. Por defecto no se filtran. |

!!! info "Si cambias --outputdir de Robot"
    Sin `metadata_dir`, el listener crea `evidoc/metadata` dentro de `${OUTPUT DIR}` de Robot. Indica ese origen al construir los reportes si no coincide con `output/evidoc/metadata`.

## :material-camera-outline: Almacenamiento

<div class="grid cards" markdown>

-   :material-folder-image: **`file` (predeterminado)**

    Guarda las imágenes en `artifacts/` y las referencia desde el JSON. Facilita inspeccionarlas.

-   :material-code-json: **`base64`**

    Incluye los bytes de las capturas codificados dentro del resultado JSON. El archivo puede crecer.

</div>

Los archivos externos registrados con `Attach File` siguen apuntando a sus rutas originales en ambos modos.

## :material-card-text-outline: Encabezado del reporte

| Clave | Ejemplo |
| --- | --- |
| `application` | Portal de pruebas |
| `project` | Proyecto QA |
| `environment` | QA |
| `requirement` | REQ-001 |
| `brand` | Mi equipo |

Los campos anteriores son opcionales y se guardan durante la captura mediante el listener o la API.

## Cambia valores para un build

```bash title="Usar otra configuración o solo PDF" hl_lines="2"
# Los argumentos explícitos tienen prioridad al generar
poetry run evidoc build --config "config/qa.toml" --formats pdf
```

!!! note "Configuración de captura y generación"
    `--config` es una opción de `build`, no del comando Robot. El listener busca el archivo local al inicializarse. Si necesitas asignar defectos, hazlo al generar con `--defect`, no en el archivo de configuración.

??? info "Compatibilidad con configuraciones anteriores"
    `source_dir` es el nombre anterior del origen de `build`; `format` acepta un único formato. En un proyecto nuevo utiliza `metadata_dir` y `formats`. También se aceptan `aplicacion`, `proyecto` y `ambiente` como alias: no uses el alias y la clave original a la vez.

[Opciones de build :material-arrow-right:](../guias/cli.md){ .md-button .md-button--primary }

*[base64]: Codificación de bytes como texto, no cifrado.
