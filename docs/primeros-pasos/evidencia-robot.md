# Registrar evidencia con Robot Framework

## 1. Integra la biblioteca y el listener

La librería proporciona las keywords. El listener abre el contexto de cada caso de prueba y guarda los resultados al terminar.

```robotframework title="tests/solicitud.robot" hl_lines="3 8-9 11" linenums="1"
*** Settings ***
Library    SeleniumLibrary
Library    evidoc.robot

*** Test Cases ***
Registrar solicitud
    Open Browser    https://example.test    chrome
    Capture Page Evidence    Solicitud abierta    INFO
    Capture Element Evidence    css:#panel-titular    Datos del titular
    ...    INFO    description=Datos ingresados
    Log Step    Validar solicitud    PASS
    [Teardown]    Close Browser
```

Este ejemplo ilustra una aplicación de prueba: sustituye la URL y el localizador, y asegúrate de que el navegador esté abierto.

## 2. Elige qué quieres capturar

=== ":material-monitor-screenshot: Página"

    ```robotframework title="Captura de página" hl_lines="3-4"
    *** Keywords ***
    Documentar formulario
        Capture Page Evidence    Formulario abierto    INFO
        ...    description=Área visible del formulario
    ```

    Registra la ventana del navegador que controla SeleniumLibrary.

=== ":material-selection: Elemento"

    ```robotframework title="Captura de elemento" hl_lines="3-5"
    *** Keywords ***
    Documentar titular
        Capture Element Evidence    css:#panel-titular    Datos del titular
        ...    INFO    include_page=${TRUE}
        ...    description=Se muestran los datos ingresados
    ```

    `include_page` añade una captura adicional para mostrar el contexto del elemento.

=== ":material-monitor: Escritorio"

    ```robotframework title="Captura de escritorio" hl_lines="3-4"
    *** Keywords ***
    Documentar aplicación
        Capture Desktop Evidence    Aplicación abierta    INFO
        ...    orientation=horizontal
    ```

    Captura el escritorio activo; no requiere SeleniumLibrary.

=== ":material-text-box-outline: Pasos y mensajes"

    ```robotframework title="Evidencia sin imagen" hl_lines="3-5"
    *** Keywords ***
    Documentar validación
        Log Step    Validación terminada    PASS
        Log Info    Folio registrado
        Log Warning    Respuesta lenta
    ```

    Los mensajes complementan el paso actual.

!!! note "Argumentos de las capturas"
    `title` es el encabezado del paso; `status` define su estado y `description` se muestra debajo de la imagen. Utiliza `orientation=horizontal` o `orientation=vertical` si necesitas indicar la orientación.

## 3. Ejecuta Robot y construye los documentos

```bash title="Terminal" hl_lines="2 4"
# Captura durante la prueba
poetry run robot --outputdir output --listener evidoc.listener tests/
# Genera después de la ejecución
poetry run evidoc build --input-dir output/evidoc/metadata --output-dir output/evidoc/reports --formats pdf,docx
```

## 4. Registra archivos descargados

```robotframework title="Adjuntar archivo existente" hl_lines="3-4"
*** Keywords ***
Registrar carátula
    Attach File    ${OUTPUT DIR}${/}caratula.pdf
    ...    description=Carátula de la póliza
```

!!! warning "El archivo debe existir"
    `Attach File` registra la ruta absoluta, no copia ni incrusta el archivo. Conserva el archivo en esa ubicación hasta generar el manifiesto y completar su uso.

## 5. Reejecuta o asigna un defecto

Repite Robot y `build` en las mismas carpetas si vuelves a ejecutar un caso. No hace falta `merge`. Para agregar una clave de Jira u otro gestor al reporte:

```bash title="Asociar el defecto al caso" hl_lines="1"
poetry run evidoc build --input-dir output/evidoc/metadata --defect "Registrar solicitud=BUG-123"
```

[Consultar todas las keywords :material-arrow-right:](../robot-library.html){ .md-button .md-button--primary }
[Guía de Robot Framework](../guias/robot-framework.md){ .md-button }
