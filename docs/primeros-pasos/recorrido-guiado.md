# Tu primer reporte

Esta prueba no necesita navegador ni un sistema externo. Generará un PDF, un DOCX y un manifiesto con un archivo de ejemplo.

## 1. Crea la prueba

Guarda este contenido como `tests/ejemplo.robot` después de [instalar EviDoc](instalacion.md).

```robotframework title="tests/ejemplo.robot" hl_lines="3 7 8 10 11" linenums="1"
*** Settings ***
Library    OperatingSystem
Library    evidoc.robot

*** Test Cases ***
Validar solicitud
    Log Step    Solicitud registrada    PASS
    Log Info    Folio de ejemplo: QA-001
    Create File    ${OUTPUT DIR}${/}solicitud.txt    Folio QA-001
    Attach File    ${OUTPUT DIR}${/}solicitud.txt
    Log Step    Evidencia preparada    PASS
```

- `Log Step` agrega un paso al reporte.
- `Log Info` agrega información al último paso.
- `Attach File` incluye la ruta del archivo en el manifiesto.

## 2. Ejecuta la prueba

=== ":material-package-variant: Poetry"

    ```bash title="Robot Framework" hl_lines="2"
    # El listener registra el inicio y fin del caso
    poetry run robot --outputdir output --listener evidoc.listener tests/ejemplo.robot
    ```

=== ":material-language-python: pip"

    ```bash title="Robot Framework" hl_lines="2"
    # Usar el entorno virtual activo
    robot --outputdir output --listener evidoc.listener tests/ejemplo.robot
    ```

Si no modificaste la configuración, encontrarás los resultados de EviDoc en `output/evidoc/metadata`.

## 3. Genera los documentos

=== "PDF y Word"

    ```bash title="Generar ambos formatos" hl_lines="1"
    poetry run evidoc build --input-dir output/evidoc/metadata --output-dir output/evidoc/reports --formats pdf,docx
    ```

=== "Solo PDF"

    ```bash title="Generar PDF" hl_lines="1"
    poetry run evidoc build --input-dir output/evidoc/metadata --output-dir output/evidoc/reports --formats pdf
    ```

Si instalaste con pip, omite el prefijo `poetry run`.

## 4. Revisa los archivos

<div class="evidoc-pipeline" markdown>

<div markdown>

:material-folder-outline: **metadata/**

JSON del caso y archivos de captura, si existen.

</div>

<div markdown>

:material-file-pdf-box: **reports/**

PDF y/o DOCX de la prueba.

</div>

<div markdown>

:material-code-json: **upload-manifest.json**

Rutas de los reportes y del archivo `solicitud.txt`.

</div>

</div>

!!! tip "Repite la prueba"
    Ejecuta de nuevo Robot y `build` con las mismas rutas. EviDoc selecciona el último resultado completo del caso y actualiza sus documentos.

[Agregar capturas con Robot :material-arrow-right:](evidencia-robot.md){ .md-button .md-button--primary }
[Ver los reportes y el manifiesto](../guias/reportes-y-salidas.md){ .md-button }
