# Comandos y keywords

Encuentra la operación que necesitas y abre su guía para consultar ejemplos y argumentos.

=== ":material-console: CLI"

    | Acción | Comando | Guía |
    | --- | --- | --- |
    | Generar documentos | `evidoc build` | [Build](../guias/cli.md#build-documentos-y-manifiesto) |
    | Combinar carpetas | `evidoc merge` | [Merge](../guias/cli.md#merge-resultados-de-varias-carpetas-opcional) |
    | Abrir manual | `evidoc docs manual` | [Instalación](../primeros-pasos/instalacion.md) |
    | Abrir keywords | `evidoc docs library` | [Libdoc](../robot-library.html) |
    | Interfaz interactiva | `evidoc tui` | [Interfaz de consola](../guias/tui.md) |

    En proyectos Poetry antepón `poetry run` a cada comando.

=== ":material-robot-outline: Robot Framework"

    | Keyword | Propósito |
    | --- | --- |
    | `Capture Page Evidence` | Capturar el navegador. |
    | `Capture Element Evidence` | Capturar un elemento. |
    | `Capture Desktop Evidence` | Capturar el escritorio. |
    | `Capture Screenshot` | Capturar desde un driver o biblioteca. |
    | `Log Step` | Registrar un paso. |
    | `Log Info` / `Log Warning` / `Log Error` | Registrar mensajes. |
    | `Attach File` | Registrar la ruta de un archivo existente. |

    [Catálogo de keywords :material-arrow-right:](../robot-library.html){ .md-button .md-button--primary }
    [Ejemplo paso a paso](../primeros-pasos/evidencia-robot.md){ .md-button }

=== ":material-language-python: API Python"

    | Método | Propósito |
    | --- | --- |
    | `EvidocAPI.start_test()` / `end_test()` | Gestionar el contexto del caso. |
    | `capture_image()` / `capture_screenshot()` | Registrar una captura. |
    | `log_step()` / `log_info()` / `log_warning()` / `log_error()` | Registrar pasos y mensajes. |
    | `attach_file()` | Registrar un archivo. |
    | `build()` | Construir documentos y manifiesto. |
    | `merge()` | Combinar resultados. |

    [API Python :material-arrow-right:](../guias/python-api.md){ .md-button .md-button--primary }
