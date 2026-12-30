# Solución de problemas

## No se genera ningún reporte

Comprueba que `--input-dir` apunta a la carpeta `metadata` con los `result.json`, o a la carpeta final con `merged-results.json`. Si usaste `--exclude-status`, comprueba que no se filtraron todos los casos. Un `build` sin `merge` funciona con cualquier carpeta de metadatos reutilizada, sin importar cuántas veces se hayan ejecutado los mismos casos.

## Falta una captura

Usa `Capture Page Evidence`, `Capture Element Evidence` o `Capture Desktop Evidence` con el listener `--listener evidoc.listener`. En las keywords actuales, el estado se pasa como argumento posicional (`INFO`, `WARN` o `FAIL`); `description=` agrega texto bajo la imagen. Consulta los argumentos en `poetry run evidoc docs library`.

## Falta un archivo en el manifiesto

Regístralo con `Attach File    ${ruta}` dentro del caso de prueba. El archivo debe existir cuando se llama a la keyword y seguir existiendo al ejecutar `build`. EviDoc informa el caso y la ruta si encuentra una referencia rota.

## Repetí un caso en la misma carpeta

No crees una carpeta nueva manualmente. Conserva tu configuración, vuelve a ejecutar el caso y repite `build`. El motor selecciona la última evidencia completa por caso. Si el último estado quedó excluido, el caso no aparece en el nuevo manifiesto; un reporte antiguo puede seguir físicamente en el destino.

## Ya no están las carpetas originales tras `merge`

El índice `merged-results.json` apunta a los `result.json` originales y sus imágenes. Mantén las carpetas de cada ejecución disponibles durante `build`; `merge` no duplica esos archivos.

## Dos casos generan el mismo nombre de reporte

EviDoc detiene `build` para evitar sobrescribir un archivo. Diferencia los nombres de los casos que comparten carpeta de salida. En Windows, considera también la longitud total de la ruta del proyecto y del nombre del caso.
