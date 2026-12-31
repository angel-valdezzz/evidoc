# CLI

Usa EviDoc desde la terminal del proyecto. Todos los ejemplos utilizan Poetry; si instalaste con pip en un entorno virtual, ejecuta `evidoc` sin el prefijo `poetry run`.

<div class="grid cards evidoc-nav" markdown>

-   :material-file-document-check-outline: **[build](#build-documentos-y-manifiesto)**

    Crear PDF, DOCX y manifiesto.

-   :material-source-merge: **[merge](#merge-resultados-de-varias-carpetas-opcional)**

    Reunir resultados de distintos directorios.

-   :material-book-open-variant: **[docs y tui](#documentacion-e-interfaz)**

    Abrir el manual, keywords o interfaz de consola.

</div>

## Build: documentos y manifiesto

**Sintaxis**

```bash title="Terminal"
poetry run evidoc build --help
```

=== "Solo PDF"

    ```bash title="Formato PDF" hl_lines="2"
    # En este ejemplo se usan las rutas predeterminadas
    poetry run evidoc build --formats pdf
    ```

=== "PDF y Word"

    ```bash title="Ambos formatos" hl_lines="1"
    poetry run evidoc build --formats pdf,docx
    ```

=== "Rutas personalizadas"

    ```bash title="Origen y destino" hl_lines="1"
    poetry run evidoc build --input-dir "output/metadata" --output-dir "output/reportes" --formats pdf,docx
    ```

### Rutas, configuración y formatos

| Opción | Tipo | Comportamiento |
| --- | --- | --- |
| `--input-dir PATH` | Ruta | Carpeta con `result.json` o un índice de `merge`. Por defecto `output/evidoc/metadata` si no hay configuración. |
| `--output-dir PATH` | Ruta | Destino de reportes y `upload-manifest.json`; predeterminado `output/evidoc/reports`. |
| `--formats pdf,docx` | Lista separada por comas | PDF, DOCX o ambos. Por defecto PDF. |
| `--config PATH` | Ruta | Archivo TOML o JSON; si lo omites se busca en el directorio actual. |

### Filtra estados

=== "Excluir fallidos"

    ```bash title="Solo casos no fallidos" hl_lines="1"
    poetry run evidoc build --exclude-status FAIL
    ```

=== "Excluir fallidos y omitidos"

    ```bash title="Excluir dos estados" hl_lines="1"
    poetry run evidoc build --exclude-status FAIL,SKIP
    ```

El valor de `--exclude-status` es una lista separada por comas. Se excluyen casos completos por estado final, no los pasos individuales. Si reejecutaste una prueba, primero se selecciona su último resultado completo y luego se aplica el filtro.

### Asigna defectos

El defecto se añade al construir el documento, no durante la captura. Es una clave de seguimiento (por ejemplo, de Jira); EviDoc no se conecta al gestor de defectos.

=== "Un caso seleccionado"

    ```bash title="Defecto único" hl_lines="1"
    poetry run evidoc build --defect BUG-123
    ```

=== "Varios casos"

    ```bash title="Defectos por nombre" hl_lines="1"
    poetry run evidoc build --defect "TC036=BUG-123" --defect "TC037=BUG-456"
    ```

=== "Varios defectos de un caso"

    ```bash title="Repetir la opción" hl_lines="1"
    poetry run evidoc build --defect "TC036=BUG-123" --defect "TC036=BUG-789"
    ```

!!! warning "El nombre tiene que identificar un caso"
    Usa el nombre de Robot (`${TEST NAME}`) o el nombre completo único. Si hay varios casos seleccionados, omitir el nombre no es válido. Si el nombre no coincide o es ambiguo, `build` se detiene.

??? info "¿Modifica result.json?"
    No. El defecto aparece en el reporte generado; los metadatos se mantienen intactos. Puedes volver a construir documentos con una asignación diferente.

## Merge: resultados de varias carpetas (opcional)

`merge` crea `merged-results.json` con referencias a los resultados originales. Repite `--input-dir` en orden de ejecución.

```bash title="Combinar dos carpetas y generar" hl_lines="2 4"
# Crear el índice
poetry run evidoc merge --input-dir output/primera/metadata --input-dir output/segunda/metadata --output-dir output/final/metadata
# Construir desde el índice
poetry run evidoc build --input-dir output/final/metadata --output-dir output/final/reports
```

| Opción de merge | Función |
| --- | --- |
| `--input-dir PATH` | Obligatoria, se puede repetir. Incluye cada directorio de metadatos. |
| `--output-dir PATH` | Obligatoria. Destino del índice. |

!!! tip "No necesitas merge para reejecuciones en la misma carpeta"
    Si todos tus resultados están en un mismo directorio, llama a `build` directamente. Conserva las carpetas originales cuando uses `merge`: el índice no copia las capturas.

## Documentación e interfaz

=== "Manual"

    ```bash
    poetry run evidoc docs manual
    ```

=== "Keywords"

    ```bash
    poetry run evidoc docs library
    ```

=== "Interfaz de consola"

    ```bash
    poetry run evidoc tui
    ```

[Reportes y manifiesto :material-arrow-right:](reportes-y-salidas.md){ .md-button }
[API equivalente](python-api.md){ .md-button }
