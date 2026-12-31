# Instalación

## Requisitos

<div class="grid cards" markdown>

-   :material-language-python: **Python 3.11 o posterior**

    Usa una versión compatible con tu proyecto (por ejemplo, Python 3.12).

-   :material-package-variant-closed: **Wheel de EviDoc**

    Ten a mano el archivo `.whl` que vas a instalar.

-   :material-robot-outline: **Robot Framework**

    Se instala como dependencia. SeleniumLibrary es adicional si necesitas capturar el navegador.

</div>

## Instala el paquete

Coloca el wheel en `assets/` del proyecto. Reemplaza el nombre por el de la versión que recibiste.

=== ":material-package-variant: Poetry"

    ```bash title="Terminal · proyecto de pruebas" hl_lines="2"
    # Instalar dentro del entorno Poetry
    poetry add "./assets/evidoc-0.1.0-py3-none-any.whl"
    poetry run evidoc --help
    ```

=== ":material-language-python: pip"

    Con tu entorno virtual ya activado:

    ```bash title="Terminal · entorno virtual" hl_lines="2"
    # Instalar en el Python activo
    python -m pip install "./assets/evidoc-0.1.0-py3-none-any.whl"
    evidoc --help
    ```

!!! success "Comprueba la instalación"
    La ayuda debe mostrar los comandos `build`, `merge`, `docs` y `tui`.

## Capturas del navegador

Si utilizas SeleniumLibrary, instala también esa biblioteca en el mismo entorno.

=== ":material-package-variant: Poetry"

    ```bash
    poetry add robotframework-seleniumlibrary
    ```

=== ":material-language-python: pip"

    ```bash
    python -m pip install robotframework-seleniumlibrary
    ```

??? info "¿Necesito SeleniumLibrary para todas las pruebas?"
    No. Para registrar pasos, mensajes y archivos basta EviDoc. Las capturas de página y de elemento requieren un navegador abierto desde SeleniumLibrary. Las capturas de escritorio requieren una sesión gráfica activa.

## Abre la documentación instalada

=== ":material-package-variant: Poetry"

    ```bash
    poetry run evidoc docs manual
    poetry run evidoc docs library
    ```

=== ":material-language-python: pip"

    ```bash
    evidoc docs manual
    evidoc docs library
    ```

El manual y la referencia de keywords están incluidos en el wheel; no necesitan Internet.

[Continuar al recorrido guiado :material-arrow-right:](recorrido-guiado.md){ .md-button .md-button--primary }
