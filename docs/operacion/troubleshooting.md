# Solución de problemas

Selecciona el problema que observas para revisar sus causas.

??? failure "No se genera ningún reporte"
    - Comprueba que `--input-dir` apunta a la carpeta que contiene los `result.json` o el índice `merged-results.json`.
    - Verifica que el filtro `--exclude-status` no haya excluido todos los casos.
    - Confirma que el listener se ejecutó y terminó cada prueba.

    ```bash title="Comprobar opciones"
    poetry run evidoc build --help
    ```

??? warning "Falta una captura"
    - Para página y elemento, confirma que SeleniumLibrary tiene un navegador activo.
    - Para escritorio, utiliza una sesión gráfica activa.
    - Importa `evidoc.robot` y ejecuta Robot con `--listener evidoc.listener`.
    - Revisa las advertencias de captura.

    [Consulta las keywords](../guias/robot-framework.md).

??? warning "Falta un archivo en el manifiesto"
    Registra el archivo con `Attach File` cuando ya exista. Debe permanecer en la misma ruta hasta construir el manifiesto y completar su uso. EviDoc comprueba que las referencias externas de los casos seleccionados existan al generar.

??? question "Repetí un caso, ¿debo usar merge?"
    No si ambas ejecuciones usan la misma carpeta de metadatos. Ejecuta `build` otra vez; seleccionará el último resultado completo por caso y conservará los no reejecutados. Si el último estado está excluido, ese caso no aparecerá en el manifiesto aunque quede un documento anterior en disco.

??? failure "Moví las carpetas después de merge"
    El índice no copia los resultados ni sus capturas. Restaura las rutas originales o reconstruye el índice con las nuevas carpetas antes de volver a generar.

??? failure "Dos pruebas generan el mismo nombre de archivo"
    EviDoc se detiene para evitar sobrescribir la evidencia de otra prueba. Diferencia los nombres cortos de los casos que comparten destino. En Windows, considera también la longitud de las rutas.

??? question "No abre la referencia de keywords"
    Abre [el catálogo de keywords](../robot-library.html) desde aquí o ejecuta `poetry run evidoc docs library` en el entorno instalado.

[Volver al recorrido guiado](../primeros-pasos/recorrido-guiado.md){ .md-button }
