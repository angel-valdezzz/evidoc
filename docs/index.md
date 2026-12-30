---
hide:
  - toc
---

# Manual de EviDoc

<div class="evidoc-hero" markdown>

<div markdown>

<span class="evidoc-kicker">DOCUMENTACIÓN · EVIDENCIAS QA</span>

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

<div class="grid cards" markdown>

-   :material-rocket-launch-outline:{ .lg .middle } **Instalar EviDoc**

    ---

    Prepara tu proyecto Poetry e instala el wheel. 

    [Ir a instalación :material-arrow-right:](primeros-pasos/instalacion.md)

-   :material-camera-outline:{ .lg .middle } **Capturar evidencia**

    ---

    Registra páginas, elementos, escritorio, pasos y adjuntos desde Robot.

    [Ver ejemplos de keywords :material-arrow-right:](guias/robot-framework.md)

-   :material-file-pdf-box:{ .lg .middle } **Construir reportes**

    ---

    Genera documentos por caso; selecciona formatos, estados y defectos.

    [Guía de build :material-arrow-right:](guias/cli.md#build-documentos-y-manifiesto)

-   :material-refresh:{ .lg .middle } **Reejecutar casos**

    ---

    Usa la misma carpeta de metadatos y recupera los últimos resultados.

    [Reejecutar sin duplicados :material-arrow-right:](guias/reportes-y-salidas.md#reejecutar-en-la-misma-carpeta)

-   :material-code-braces:{ .lg .middle } **Integrar desde Python**

    ---

    Captura resultados y crea reportes con la API pública.

    [Consultar API Python :material-arrow-right:](guias/python-api.md)

-   :material-tune-variant:{ .lg .middle } **Configurar mi proyecto**

    ---

    Define carpetas, formatos, almacenamiento y encabezados.

    [Configurar EviDoc :material-arrow-right:](primeros-pasos/configuracion-basica.md)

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

[Qué es EviDoc](panorama/que-es-evidoc.md) · [Interfaz de consola](guias/tui.md) · [Referencia técnica](referencia/index.md)
