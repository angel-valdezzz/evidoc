# Buenas prácticas

## Evidencia fácil de leer

- [ ] Nombra la prueba según la operación que valida.
- [ ] Separa acciones y verificaciones mediante `Log Step`.
- [ ] Captura pantallas con contexto suficiente para entender el resultado.
- [ ] Describe qué se está comprobando, no solo lo que aparece en pantalla.

## Organización de archivos

- Mantén metadatos y reportes en carpetas diferentes.
- Usa una carpeta de metadatos estable para las reejecuciones del mismo conjunto de casos.
- Conserva las capturas y adjuntos originales mientras necesites construir o cargar los documentos.
- Usa `upload-manifest.json` para identificar los archivos de la última generación, especialmente cuando apliques filtros.

!!! warning "Protege los datos de tus pruebas"
    Revisa las imágenes, mensajes y archivos antes de compartirlos. Evita registrar credenciales, datos personales o información de clientes que no sea necesaria para la evidencia. El almacenamiento `base64` no cifra ni protege las capturas.

## Reutiliza los resultados

Repite `build` cuando cambies formatos, estados o defectos. No es necesario repetir las pruebas solo para cambiar la salida.

[Reportes y reejecuciones](../guias/reportes-y-salidas.md){ .md-button }
