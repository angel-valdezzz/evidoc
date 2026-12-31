---
hide:
  - toc
---

# Manual de EviDoc

<div class="evidoc-hero" markdown>

<div markdown>

## De una prueba a un entregable

Captura lo que sucede durante tus pruebas y genera evidencias PDF o Word, sin volver a ejecutar el caso.

[Empezar con Robot Framework :material-arrow-right:](primeros-pasos/evidencia-robot.md){ .md-button .md-button--primary }
[Ver comandos](guias/cli.md){ .md-button }

</div>

<div class="evidoc-flow" markdown>

**:material-robot-outline: Ejecuta**  
Robot Framework o Python

:material-arrow-down:

**:material-database-outline: Registra**  
Pasos, capturas y archivos

:material-arrow-down:

**:material-file-document-check-outline: Construye**  
PDF, Word y manifiesto

</div>

</div>

## ¿Qué necesitas hacer?

<div class="grid cards evidoc-nav" markdown>

-   :material-rocket-launch-outline: **[Instalar EviDoc](primeros-pasos/instalacion.md)**

    Prepara tu proyecto Poetry e instala el wheel.

-   :material-camera-outline: **[Capturar evidencia](primeros-pasos/evidencia-robot.md)**

    Agrega capturas, pasos y adjuntos a tus pruebas de Robot.

-   :material-file-pdf-box: **[Construir reportes](guias/cli.md#build-documentos-y-manifiesto)**

    Selecciona formatos, estados y defectos.

-   :material-refresh: **[Reejecutar casos](guias/reportes-y-salidas.md#reejecutar-en-la-misma-carpeta)**

    Actualiza reportes sin cambiar de carpeta de metadatos.

-   :material-language-python: **[Integrar desde Python](guias/python-api.md)**

    Registra resultados y genera documentos con la API.

-   :material-tune-variant: **[Configurar mi proyecto](primeros-pasos/configuracion-basica.md)**

    Personaliza carpetas, formatos y encabezados.

</div>


## Ruta rápida

<div class="evidoc-steps" markdown>

1. **Instala** el wheel en el entorno de tus pruebas.
2. **Captura** evidencia con el listener y las keywords.
3. **Construye** el PDF, DOCX y manifiesto.
4. **Consulta** los archivos en tu carpeta de reportes.

</div>

!!! tip "¿Algo no funciona?"
    Consulta [Solución de problemas](operacion/troubleshooting.md) para localizar problemas de rutas, capturas, archivos externos y reejecuciones.

[Qué es EviDoc](panorama/que-es-evidoc.md) · [Interfaz de consola](guias/tui.md) · [Referencia](referencia/index.md)
