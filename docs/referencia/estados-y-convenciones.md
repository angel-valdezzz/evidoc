# Estados y convenciones

## Estados admitidos

| Estado | Significado | Ejemplo |
| --- | --- | --- |
| <span class="evidoc-status pass">PASS</span> | Prueba o paso satisfactorio. | El formulario muestra el folio. |
| <span class="evidoc-status fail">FAIL</span> | Error funcional o técnico. | La operación no se completó. |
| <span class="evidoc-status warn">WARN</span> | Hallazgo que requiere atención. | Respuesta más lenta de lo habitual. |
| <span class="evidoc-status info">INFO</span> | Información de contexto. | Pantalla inicial. |
| <span class="evidoc-status skip">SKIP</span> | Caso omitido. | Prueba no ejecutada. |

!!! note "Estado del caso y estado del paso"
    Robot Framework determina el resultado final del caso. Un `Log Error` o una captura registrada con `FAIL` no cambia ese resultado por sí sola. `--exclude-status` filtra por el estado final del caso, no por el de un paso.

## Nombres y descripciones

=== "Nombres de prueba"

    - Usa un nombre que permita identificar el caso en los resultados y en el archivo de reporte.
    - Evita nombres idénticos entre suites si los documentos se escriben en la misma carpeta.

=== "Pasos"

    - Describe una acción o verificación: **Enviar solicitud**, **Consultar folio**, **Validar confirmación**.
    - Usa el estado que corresponda y los mensajes para explicar lo que ocurrió.

=== "Capturas y archivos"

    - Usa el argumento `description` cuando la imagen necesite contexto.
    - Adjunta únicamente archivos relevantes que puedas conservar mientras los utilices.

[Buenas prácticas](../operacion/buenas-practicas.md){ .md-button }
