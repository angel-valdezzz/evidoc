# Robot Framework

EviDoc ofrece una biblioteca de keywords para registrar capturas, pasos, mensajes y archivos. El listener abre y cierra el contexto de cada prueba.

<div class="grid cards evidoc-nav" markdown>

-   :material-book-open-variant: **[Catálogo de keywords](../robot-library.html)**

    Consulta las nueve keywords, sus argumentos, ejemplos y valores de retorno en español.

-   :material-play-circle-outline: **[Registrar evidencia paso a paso](../primeros-pasos/evidencia-robot.md)**

    Integra la biblioteca con tu suite y genera los reportes de una ejecución.

</div>

## Ejemplo de uso

```robotframework title="tests/importe.robot" hl_lines="2 7-8"
*** Settings ***
Library    evidoc.robot

*** Test Cases ***
Validar importe
    Should Be Equal As Numbers    1250    1250
    Log Step    Validar importe    PASS
    Log Info    Importe verificado
```

Ejecuta las pruebas con el listener:

```bash title="Terminal"
poetry run robot --outputdir output --listener evidoc.listener tests/
```

!!! tip "Consulta sin conexión"
    El catálogo se incluye con EviDoc. Puedes abrirlo directamente desde el manual o con `poetry run evidoc docs library` (sin `poetry run` si no utilizas Poetry).

[ :material-book-open-variant: Abrir catálogo de keywords](../robot-library.html){ .md-button .md-button--primary }
