# Interfaz de consola

Si prefieres seleccionar las carpetas y generar un formato desde una interfaz interactiva, ejecuta:

```bash title="Terminal"
poetry run evidoc tui
```

## Generar un reporte

<div class="evidoc-steps" markdown>

1. Abre **Operación** con ++f2++.
2. Selecciona la carpeta de metadatos (por ejemplo, `output/evidoc/metadata`).
3. Selecciona el destino de los documentos (por ejemplo, `output/evidoc/reports`).
4. Elige **Reporte PDF** o **Reporte DOCX**.
5. Pulsa **Generar reporte** o ++ctrl+g++.

</div>

!!! tip "Rutas de origen y salida"
    Puedes escribirlas directamente; en Windows también están disponibles los botones **Explorar**. La interfaz tiene sus propios valores iniciales `./results` y `./reports`, así que indica tus rutas reales antes de generar.

## Atajos de teclado

| Atajo | Acción |
| --- | --- |
| ++f1++ | Abrir bienvenida. |
| ++f2++ | Abrir operación. |
| ++ctrl+s++ | Elegir carpeta de metadatos. |
| ++ctrl+o++ | Elegir destino. |
| ++ctrl+g++ | Generar documentos. |

!!! info "¿Cuándo usar CLI?"
    Si quieres generar PDF y DOCX juntos, filtrar estados, asociar defectos o combinar carpetas, utiliza los [comandos de consola](cli.md).

[Ver opciones de build :material-arrow-right:](cli.md){ .md-button .md-button--primary }
