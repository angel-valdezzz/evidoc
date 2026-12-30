# ¿Qué es EviDoc?

EviDoc es una herramienta para registrar lo que sucede durante una prueba y convertir esa evidencia en un **PDF o Word por caso de prueba**. Puedes integrarla en Robot Framework o utilizarla directamente desde Python.

## De la ejecución al reporte

<div class="evidoc-pipeline" markdown>

<div markdown>
:material-play-circle-outline: **Ejecuta**

Tu framework realiza las acciones y validaciones.
</div>

<div markdown>
:material-camera-outline: **Captura**

EviDoc guarda pasos, mensajes, imágenes y rutas de archivos.
</div>

<div markdown>
:material-file-document-check-outline: **Genera**

`build` convierte los resultados en documentos y un manifiesto.
</div>

</div>

!!! tip "Captura una vez, genera cuando quieras"
    El reporte se construye desde los metadatos en disco. Puedes cambiar los formatos, aplicar un filtro o añadir una clave de defecto sin volver a ejecutar la prueba.

## ¿Qué puedes obtener?

<div class="grid cards" markdown>

-   :material-file-pdf-box: **PDF**

    Evidencia por caso para compartir y revisar.

-   :material-file-word-box: **DOCX**

    Documento editable del mismo caso.

-   :material-code-json: **Metadatos y manifiesto**

    Resultados estructurados y una lista de archivos para integraciones.

</div>

## ¿Qué no hace EviDoc?

EviDoc **no sustituye tu framework de pruebas** ni administra ejecuciones. Tu automatización sigue siendo responsable de las acciones, las verificaciones y el estado de cada caso. EviDoc registra y presenta la evidencia.

[Instalar EviDoc :material-arrow-right:](../primeros-pasos/instalacion.md){ .md-button .md-button--primary }
[Ver un ejemplo completo](../primeros-pasos/recorrido-guiado.md){ .md-button }

*[DOCX]: Formato de documento editable de Microsoft Word.
*[PDF]: Formato de documento portátil.
