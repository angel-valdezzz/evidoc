# Robot Framework

Importa `evidoc.robot` y ejecuta las pruebas con `--listener evidoc.listener`. La biblioteca registra evidencia; el listener crea y cierra el contexto de cada prueba automáticamente.

```robotframework title="Importar la biblioteca" hl_lines="2"
*** Settings ***
Library    evidoc.robot
```

```bash title="Ejecutar con el listener" hl_lines="1"
poetry run robot --outputdir output --listener evidoc.listener tests/
```

[ :material-book-open-variant: Abrir catálogo completo de keywords](../robot-library.html){ .md-button .md-button--primary }
[Guía paso a paso](../primeros-pasos/evidencia-robot.md){ .md-button }

La referencia Libdoc es el mismo archivo HTML incluido con EviDoc y funciona también sin Internet.

## Capturas

### Capture Page Evidence

```robotframework title="Capturar el navegador"
Capture Page Evidence    Formulario abierto    INFO
...    description=Vista antes de confirmar
```

### Capture Element Evidence

```robotframework title="Capturar un elemento" hl_lines="2"
Capture Element Evidence    css:#resultado    Resultado visible    PASS
...    include_page=${TRUE}
...    description=El sistema muestra el folio
```

### Capture Desktop Evidence

```robotframework title="Capturar el escritorio"
Capture Desktop Evidence    Ventana de confirmación    INFO
...    orientation=horizontal
```

| Argumento | Aplica a | Uso |
| --- | --- | --- |
| `title` | Las tres | Título visible del paso. Obligatorio. |
| `status=INFO` | Las tres | Estado del paso; por ejemplo, `PASS` o `WARN`. |
| `orientation=None` | Las tres | `horizontal` o `vertical`. Opcional. |
| `description=None` | Las tres | Texto junto a la captura. |
| `locator` | Element | Localizador de SeleniumLibrary. Obligatorio. |
| `include_page=False` | Element | Captura adicional del navegador como contexto. |

!!! warning "Navegador o sesión gráfica"
    Página y elemento requieren SeleniumLibrary con un navegador activo. Escritorio requiere una sesión gráfica activa. Ante un fallo de captura, EviDoc avisa; no convierte por sí solo el caso de Robot en FAIL.

??? info "Capture Screenshot: controlador explícito"
    Esta keyword ofrece una alternativa cuando tienes acceso al driver o cuando puedes identificar una biblioteca. No recibe los argumentos `status` u `orientation`.

    ```robotframework title="Captura desde biblioteca"
    Capture Screenshot    library=SeleniumLibrary
    ...    title=Confirmación    description=Folio visible
    ```

    Argumentos: `driver=None`, `element=None`, `title=None`, `description=None`, `library=None`. Debe existir un driver explícito o una biblioteca desde la que resolverlo. Con una biblioteca que expone `find_element` puedes pasar un localizador en `element`.

## Pasos y mensajes

=== "Log Step"

    ```robotframework
    Log Step    Validar solicitud    PASS
    ```

    `title` y `status=INFO`. Crea un paso sin captura.

=== "Log Info"

    ```robotframework
    Log Info    Folio generado
    ```

    Agrega contexto al paso actual.

=== "Log Warning"

    ```robotframework
    Log Warning    Respuesta lenta
    ```

    Registra una advertencia sin marcar Robot como fallido.

=== "Log Error"

    ```robotframework
    Log Error    No se encontró el campo
    ```

    Registra un mensaje con nivel FAIL; si quieres fallar el caso Robot, utiliza una aserción o keyword de Robot por separado.

## Attach File

```robotframework title="Archivo existente" hl_lines="1"
Attach File    ${OUTPUT DIR}${/}caratula.pdf
...    description=Carátula descargada
```

`path` es obligatorio; `description=None` es opcional. Se registra la ruta absoluta y se agrega al manifiesto, sin copiar el archivo ni incrustarlo en el documento.

## Configuración y ejecución

El listener usa como base `${OUTPUT DIR}/evidoc/metadata` si no configuras `metadata_dir`. Puedes guardar todos tus intentos en el mismo origen y reconstruir reportes cuando lo necesites.

[Configurar el listener](../primeros-pasos/configuracion-basica.md){ .md-button }
[Catálogo de keywords :material-arrow-right:](../robot-library.html){ .md-button }
