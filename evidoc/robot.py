"""Biblioteca de Robot Framework para registrar evidencias de pruebas con EviDoc.

Permite construir una narrativa de la ejecución con capturas de pantalla, pasos,
mensajes y archivos. EviDoc conserva esos resultados y puede generar reportes
PDF o DOCX posteriormente, sin volver a ejecutar las pruebas.

= Instalación y configuración =

Instala EviDoc en el mismo entorno de Python donde ejecutas Robot Framework.
Importa la biblioteca en la sección Settings de tu suite:

| ``*** Settings ***``
| Library    evidoc.robot

Para capturar páginas o elementos de un navegador, importa también
SeleniumLibrary y abre el navegador antes de utilizar esas keywords.
La captura del escritorio y los mensajes no requieren SeleniumLibrary.

Ejecuta la suite con el listener para crear y cerrar el contexto de cada caso.
Por ejemplo, desde un proyecto gestionado con Poetry:

| poetry run robot --outputdir output --listener evidoc.listener tests/

Después puedes generar los documentos desde los metadatos de la ejecución:

| poetry run evidoc build --input-dir output/evidoc/metadata --output-dir output/evidoc/reports --formats pdf,docx

= Elegir una keyword =

| =Necesidad= | =Keyword= |
| Capturar la ventana del navegador | `Capture Page Evidence` |
| Capturar un elemento localizado | `Capture Element Evidence` |
| Capturar el escritorio activo | `Capture Desktop Evidence` |
| Usar un controlador o biblioteca explícitos | `Capture Screenshot` |
| Registrar un paso sin imagen | `Log Step` |
| Añadir mensajes al paso | `Log Info`, `Log Warning`, `Log Error` |
| Registrar un archivo existente | `Attach File` |

= Ejemplo de una prueba =

| ``*** Settings ***``
| Library    evidoc.robot
|
| ``*** Test Cases ***``
| Validar importe
|     Should Be Equal As Numbers    1250    1250
|     Log Step    Validar importe    PASS
|     Log Info    El importe coincide con el esperado

= Estados y comportamiento =

Los pasos aceptan PASS, FAIL, WARN, INFO y SKIP; el valor por defecto es INFO.
Estos estados pertenecen a la evidencia. No sustituyen las aserciones de Robot
Framework ni modifican por sí mismos el resultado de un caso.

Las keywords necesitan un contexto de prueba abierto por el listener. Si falta,
EviDoc registra una advertencia en lugar de guardar evidencia. Las capturas que
no se pueden obtener normalmente devuelven None y registran una advertencia.

Cada captura de página, elemento o escritorio crea su propio paso. Los mensajes
se agregan al paso actual. Los archivos adjuntos se registran por ruta para
el manifiesto, sin copiar ni incrustar el archivo.

Usa títulos que describan la acción o el resultado de negocio y evita capturar
datos sensibles innecesarios.
"""

from __future__ import annotations

from pathlib import Path
from typing import Any, cast

from robot.api import logger
from robot.api.deco import keyword, library
from robot.libraries.BuiltIn import BuiltIn

from evidoc import api
from evidoc.infrastructure.capture import desktop_bytes, screenshot_bytes

ROBOT_LIBRARY_SCOPE = "GLOBAL"
ROBOT_AUTO_KEYWORDS = False
ROBOT_LIBRARY_DOC_FORMAT = "ROBOT"


@library(scope="GLOBAL", auto_keywords=False, doc_format="ROBOT")
class RobotLibrary:
    """Biblioteca de evidencias para Robot Framework."""

    @staticmethod
    def _warning(message: str) -> None:
        api.get_current_api()._warn(message)
        logger.warn(message)

    @staticmethod
    def _selenium() -> Any:
        library = BuiltIn().get_library_instance("SeleniumLibrary")
        if getattr(library, "driver", None) is None:
            raise RuntimeError("SeleniumLibrary has no active browser")
        return library

    @staticmethod
    def _capture(
        target: Any,
        title: str,
        status: str,
        kind: str,
        orientation: str | None,
        description: str | None = None,
    ) -> str | None:
        try:
            return api.capture_image(
                screenshot_bytes(target),
                title=title,
                status=status,
                capture=kind,
                orientation=orientation,
                description=description,
            )
        except Exception as exc:
            RobotLibrary._warning(f"Unable to capture {kind} evidence: {exc}")
            return None

    @keyword("Capture Page Evidence")
    def capture_page_evidence(
        self,
        title: str,
        status: str = "INFO",
        orientation: str | None = None,
        description: str | None = None,
    ) -> str | None:
        """Captura el área visible del navegador activo y crea un paso con la imagen.

        Utiliza el controlador de SeleniumLibrary. Es útil para documentar el estado de
        una pantalla antes o después de una acción o validación.

        = Argumentos =

        | =Argumento= | =Descripción= |
        | title | Título visible del paso y la captura. Obligatorio. |
        | status | Estado de la evidencia: PASS, FAIL, WARN, INFO o SKIP. Por defecto, INFO. |
        | orientation | Orientación sugerida para el documento: horizontal, vertical o None. |
        | description | Texto complementario de la imagen. Por defecto, None. |

        = Ejemplo =

        Con un navegador abierto y un formulario disponible:

        | ``*** Keywords ***``
        | Documentar confirmación
        |     Wait Until Element Is Visible    css:#confirmacion
        |     Capture Page Evidence    Solicitud confirmada    PASS
        |     ...    orientation=horizontal
        |     ...    description=La aplicación muestra el folio generado

        = Retorno =

        El identificador del artefacto registrado (texto) o None si no se obtiene
        la captura o no existe un contexto activo.

        = Consideraciones =

        Requiere SeleniumLibrary con un navegador activo. Captura el área visible,
        no toda la altura de una página con desplazamiento. Para un elemento específico,
        consulta `Capture Element Evidence`.
        """
        try:
            return self._capture(
                self._selenium().driver, title, status, "page", orientation, description
            )
        except Exception as exc:
            self._warning(f"Unable to capture page evidence: {exc}")
            return None

    @keyword("Capture Element Evidence")
    def capture_element_evidence(
        self,
        locator: str,
        title: str,
        status: str = "INFO",
        orientation: str | None = None,
        include_page: bool = False,
        description: str | None = None,
    ) -> str | None:
        """Captura un elemento de la página identificado mediante un localizador.

        Permite destacar una sección, un mensaje o un dato concreto sin registrar
        toda la ventana del navegador.

        = Argumentos =

        | =Argumento= | =Descripción= |
        | locator | Localizador admitido por SeleniumLibrary, como id:folio o css:#resultado. Obligatorio. |
        | title | Título visible del paso. Obligatorio. |
        | status | Estado PASS, FAIL, WARN, INFO o SKIP. Por defecto, INFO. |
        | orientation | horizontal, vertical o None. |
        | include_page | Si es True, captura primero el navegador como contexto. Por defecto, False. |
        | description | Descripción opcional de la imagen del elemento. |

        = Ejemplo =

        | ``*** Keywords ***``
        | Documentar folio
        |     Wait Until Element Is Visible    css:#folio
        |     Capture Element Evidence    css:#folio    Folio generado    PASS
        |     ...    include_page=${TRUE}
        |     ...    description=Identificador de la solicitud

        = Retorno =

        El identificador del artefacto del elemento o None si la captura no llega
        a registrarse.

        = Consideraciones =

        Requiere SeleniumLibrary y un navegador activo. Usa un localizador estable.
        Con include_page=True se intenta registrar una captura adicional como un
        paso separado titulado Contexto: seguido del título. La captura del elemento
        sigue siendo el valor de retorno.
        """
        try:
            library = self._selenium()
            element = library.find_element(locator)
            if include_page:
                self._capture(library.driver, f"Contexto: {title}", status, "page", orientation)
            return self._capture(element, title, status, "element", orientation, description)
        except Exception as exc:
            self._warning(f"Unable to capture element evidence: {exc}")
            return None

    @keyword("Capture Desktop Evidence")
    def capture_desktop_evidence(
        self,
        title: str,
        status: str = "INFO",
        orientation: str | None = None,
        description: str | None = None,
    ) -> str | None:
        """Captura el escritorio virtual de la sesión gráfica y crea un paso con la imagen.

        Es útil para evidencias de aplicaciones de escritorio, ventanas nativas
        o diálogos que no pertenecen al contenido del navegador.

        = Argumentos =

        | =Argumento= | =Descripción= |
        | title | Nombre del paso y la imagen. Obligatorio. |
        | status | Estado PASS, FAIL, WARN, INFO o SKIP. Por defecto, INFO. |
        | orientation | horizontal, vertical o None. |
        | description | Texto opcional que acompaña a la imagen. |

        = Ejemplo =

        | ``*** Keywords ***``
        | Documentar ventana nativa
        |     Log Step    Verificar descarga    INFO
        |     Capture Desktop Evidence    Diálogo de descarga    INFO
        |     ...    orientation=horizontal
        |     ...    description=Ventana de confirmación del sistema

        = Retorno =

        El identificador del artefacto o None cuando no se puede registrar.

        = Consideraciones =

        No necesita SeleniumLibrary, pero sí una sesión gráfica accesible.
        Puede abarcar varios monitores y mostrar otras aplicaciones; revisa los datos
        sensibles antes de capturar. En un entorno sin escritorio, utiliza una captura
        compatible con el controlador de la aplicación.
        """
        try:
            return api.capture_image(
                desktop_bytes(),
                title=title,
                status=status,
                capture="desktop",
                orientation=orientation,
                description=description,
            )
        except Exception as exc:
            self._warning(f"Unable to capture desktop evidence: {exc}")
            return None

    @keyword("Log Step")
    def log_step(self, title: str, status: str = "INFO") -> None:
        """Registra un paso con título y estado sin necesidad de incluir una imagen.

        Utiliza esta keyword para dividir la evidencia en acciones o validaciones
        significativas. Los mensajes posteriores se asocian al nuevo paso.

        = Argumentos =

        | =Argumento= | =Descripción= |
        | title | Nombre del paso que se mostrará en el reporte. Obligatorio. |
        | status | Estado PASS, FAIL, WARN, INFO o SKIP. Por defecto, INFO. |

        = Ejemplo =

        | ``*** Keywords ***``
        | Validar monto
        |     [Arguments]    ${esperado}    ${obtenido}
        |     Should Be Equal As Numbers    ${esperado}    ${obtenido}
        |     Log Step    Validar importe    PASS
        |     Log Info    Importe verificado: ${obtenido}

        = Retorno =

        No devuelve ningún valor.

        = Consideraciones =

        El estado pertenece al paso de evidencia y no modifica el resultado del caso
        de Robot. Utiliza las aserciones de Robot para validar el comportamiento.
        """
        api.log_step(title, status)

    @keyword("Capture Screenshot")
    def capture_screenshot(
        self,
        driver: Any | None = None,
        element: Any | None = None,
        title: str | None = None,
        description: str | None = None,
        library: str | None = None,
    ) -> str | None:
        """Captura una imagen desde un controlador o una biblioteca de Robot Framework.

        Es una alternativa cuando necesitas proporcionar el objeto de captura de forma
        explícita, en lugar de depender de la integración directa con SeleniumLibrary.

        = Argumentos =

        | =Argumento= | =Descripción= |
        | driver | Controlador compatible con capturas de pantalla. Por defecto, None. |
        | element | Objeto de elemento o, si library permite find_element, un localizador. |
        | title | Título del artefacto. Si no se indica, se usa Screenshot. |
        | description | Descripción complementaria de la imagen. |
        | library | Nombre de una biblioteca importada. Si se indica, se resuelve su driver o la instancia de la biblioteca. |

        = Ejemplo =

        Si SeleniumLibrary tiene un navegador abierto:

        | ``*** Keywords ***``
        | Capturar desde biblioteca
        |     Capture Screenshot    library=SeleniumLibrary
        |     ...    title=Pantalla de resultados
        |     ...    description=Resultados después de la consulta

        Si ya dispones de un controlador en una variable de Robot:

        | ``*** Keywords ***``
        | Capturar desde controlador
        |     [Arguments]    ${driver}
        |     Capture Screenshot    driver=${driver}    title=Estado de la aplicación

        = Retorno =

        El identificador del artefacto o None si falla la captura o el registro.

        = Consideraciones =

        Debes proporcionar driver o library; de lo contrario, se genera un ValueError.
        Si proporcionas library, tiene prioridad sobre driver. Los errores al resolver
        la biblioteca o localizar un elemento pueden propagarse a Robot.

        Con almacenamiento en archivos, el objeto debe ofrecer screenshot() o
        save_screenshot(); la imagen se asocia al paso actual (o se crea Artifacts si
        no hay un paso). Con almacenamiento base64, la captura por bytes crea un paso
        nuevo. Esta keyword no admite status ni orientation; para esas opciones utiliza
        las keywords específicas de página, elemento o escritorio.
        """
        target = driver
        if library:
            instance = BuiltIn().get_library_instance(library)
            target = getattr(instance, "driver", None) or instance
            if isinstance(element, str) and hasattr(instance, "find_element"):
                element = instance.find_element(element)
        if target is None:
            raise ValueError("Capture Screenshot requires a driver or an explicit library name.")
        return api.capture_screenshot(target, element=element, title=title, description=description)

    @keyword("Attach File")
    def attach_file(self, path: str | Path, description: str | None = None) -> str | None:
        """Registra un archivo existente en el manifiesto de carga de EviDoc.

        Úsalo para asociar archivos descargados, respuestas exportadas o documentos
        generados durante una prueba, conservando su ubicación original.

        = Argumentos =

        | =Argumento= | =Descripción= |
        | path | Ruta del archivo local. Obligatorio. Se resuelve a una ruta absoluta. |
        | description | Descripción opcional para identificar el archivo. |

        = Ejemplo =

        En una suite que también importa OperatingSystem:

        | ``*** Keywords ***``
        | Registrar carátula
        |     ${archivo}=    Set Variable    ${OUTPUT DIR}${/}caratula.pdf
        |     File Should Exist    ${archivo}
        |     Attach File    ${archivo}    description=Carátula descargada

        = Retorno =

        El identificador del archivo registrado o None si no existe o no hay un
        contexto de prueba activo.

        = Consideraciones =

        El archivo no se copia ni se incrusta en el PDF o DOCX: se incluye su ruta
        en el manifiesto. No lo elimines ni lo muevas antes de utilizar el manifiesto.
        """
        return api.attach_file(path, description)

    @keyword("Log Info")
    def log_info(self, message: str) -> None:
        """Agrega un mensaje informativo al paso actual de la evidencia.

        Úsalo para explicar el resultado de una operación, registrar un identificador
        o añadir información que ayude a interpretar un paso.

        = Argumentos =

        | =Argumento= | =Descripción= |
        | message | Texto que se registra con nivel INFO. Obligatorio. |

        = Ejemplo =

        | ``*** Keywords ***``
        | Registrar identificador
        |     [Arguments]    ${folio}
        |     Log Step    Consultar solicitud    PASS
        |     Log Info    Folio localizado: ${folio}

        = Retorno =

        No devuelve ningún valor.

        Si todavía no hay un paso, EviDoc crea el paso Runtime messages para registrar
        el mensaje. Evita incluir datos sensibles innecesarios.
        """
        api.log_info(message)

    @keyword("Log Warning")
    def log_warning(self, message: str) -> None:
        """Agrega un mensaje de advertencia al paso actual de la evidencia.

        Úsalo cuando detectes una condición que merece atención, pero que no impide
        necesariamente continuar con la prueba.

        = Argumentos =

        | =Argumento= | =Descripción= |
        | message | Texto de la advertencia, con nivel WARN. Obligatorio. |

        = Ejemplo =

        | ``*** Keywords ***``
        | Registrar lentitud
        |     [Arguments]    ${segundos}
        |     Log Step    Medir respuesta    INFO
        |     IF    ${segundos} > 5
        |         Log Warning    La respuesta superó los cinco segundos
        |     END

        = Retorno =

        No devuelve ningún valor.

        = Consideraciones =

        No cambia por sí mismo el estado del paso ni el resultado de Robot.
        Si no hay un paso, se crea Runtime messages.
        """
        api.log_warning(message)

    @keyword("Log Error")
    def log_error(self, message: str) -> None:
        """Agrega un mensaje de error al paso actual de la evidencia.

        Permite registrar qué ocurrió cuando una validación no se cumple o cuando
        la aplicación se comporta de forma inesperada.

        = Argumentos =

        | =Argumento= | =Descripción= |
        | message | Texto del error, con nivel FAIL. Obligatorio. |

        = Ejemplo =

        | ``*** Keywords ***``
        | Validar respuesta
        |     [Arguments]    ${codigo}
        |     IF    ${codigo} != 200
        |         Log Step    Validar respuesta    FAIL
        |         Log Error    Código recibido: ${codigo}
        |         Fail    Se esperaba el código 200
        |     END

        = Retorno =

        No devuelve ningún valor.

        = Consideraciones =

        Esta keyword documenta un error, pero no hace fallar el caso de Robot ni
        modifica por sí misma el estado del paso. Usa Fail o una aserción si necesitas
        que el caso termine como fallido. Si falta un paso, se crea Runtime messages.
        """
        api.log_error(message)


# Keep both supported library imports on the same documentation source.
RobotLibrary.__doc__ = __doc__
_LIBRARY = RobotLibrary()


@keyword("Capture Page Evidence")
def capture_page_evidence(
    title: str,
    status: str = "INFO",
    orientation: str | None = None,
    description: str | None = None,
) -> str | None:
    return cast(str | None, _LIBRARY.capture_page_evidence(title, status, orientation, description))


@keyword("Capture Element Evidence")
def capture_element_evidence(
    locator: str,
    title: str,
    status: str = "INFO",
    orientation: str | None = None,
    include_page: bool = False,
    description: str | None = None,
) -> str | None:
    return cast(
        str | None,
        _LIBRARY.capture_element_evidence(
            locator, title, status, orientation, include_page, description
        ),
    )


@keyword("Capture Desktop Evidence")
def capture_desktop_evidence(
    title: str,
    status: str = "INFO",
    orientation: str | None = None,
    description: str | None = None,
) -> str | None:
    return cast(
        str | None, _LIBRARY.capture_desktop_evidence(title, status, orientation, description)
    )


@keyword("Log Step")
def log_step(title: str, status: str = "INFO") -> None:
    _LIBRARY.log_step(title, status)


@keyword("Capture Screenshot")
def capture_screenshot(
    driver: Any | None = None,
    element: Any | None = None,
    title: str | None = None,
    description: str | None = None,
    library: str | None = None,
) -> str | None:
    return cast(
        str | None,
        _LIBRARY.capture_screenshot(
            driver=driver,
            element=element,
            title=title,
            description=description,
            library=library,
        ),
    )


@keyword("Attach File")
def attach_file(path: str | Path, description: str | None = None) -> str | None:
    return cast(str | None, _LIBRARY.attach_file(path, description))


@keyword("Log Info")
def log_info(message: str) -> None:
    _LIBRARY.log_info(message)


@keyword("Log Warning")
def log_warning(message: str) -> None:
    _LIBRARY.log_warning(message)


@keyword("Log Error")
def log_error(message: str) -> None:
    _LIBRARY.log_error(message)


# Libdoc inspects the public module-level keywords rather than their delegates.
capture_page_evidence.__doc__ = RobotLibrary.capture_page_evidence.__doc__
capture_element_evidence.__doc__ = RobotLibrary.capture_element_evidence.__doc__
capture_desktop_evidence.__doc__ = RobotLibrary.capture_desktop_evidence.__doc__
log_step.__doc__ = RobotLibrary.log_step.__doc__
capture_screenshot.__doc__ = RobotLibrary.capture_screenshot.__doc__
attach_file.__doc__ = RobotLibrary.attach_file.__doc__
log_info.__doc__ = RobotLibrary.log_info.__doc__
log_warning.__doc__ = RobotLibrary.log_warning.__doc__
log_error.__doc__ = RobotLibrary.log_error.__doc__
