# Reportes y reejecuciones

EviDoc genera un PDF o DOCX **por caso**, junto con un manifiesto JSON de los archivos que puedes enviar a otra herramienta.

<div class="grid cards" markdown>

-   :material-file-pdf-box: **PDF**

    Documento listo para compartir con negocio o auditoría.

-   :material-file-word-box: **DOCX**

    Documento editable para revisión y anexos.

-   :material-code-json: **Manifiesto**

    Rutas absolutas de los documentos generados y archivos externos registrados.

</div>

## Construir documentos

```bash
poetry run evidoc build --input-dir ruta/metadata --output-dir ruta/reports --formats pdf,docx
```

Las rutas anteriores son ejemplos; puedes configurarlas como prefieras. El nombre del documento deriva del nombre del caso.

```text
ruta/
├── metadata/
│   └── run-<run_id>/
│       ├── test-<test_id>/result.json
│       └── test-<test_id>/result.json
└── reports/
    ├── TC036.pdf
    ├── TC036.docx
    └── upload-manifest.json
```

## Reejecutar en la misma carpeta

No necesitas crear una carpeta por ejecución ni ejecutar `merge` si todos los intentos se guardan en el mismo directorio de metadatos. Repite tus comandos habituales y vuelve a ejecutar `build`.

<div class="evidoc-comparison" markdown>

<div markdown>

**Primera ejecución**

| Caso | Estado |
| --- | --- |
| TC-01 | <span class="evidoc-status pass">PASS</span> |
| TC-02 | <span class="evidoc-status fail">FAIL</span> |

</div>

<div markdown>

**Reejecución parcial**

| Caso | Estado |
| --- | --- |
| TC-02 | <span class="evidoc-status pass">PASS</span> |

</div>

<div class="evidoc-selected" markdown>

**Siguiente build**

| Caso | Estado |
| --- | --- |
| TC-01 | <span class="evidoc-status pass">PASS</span> |
| TC-02 | <span class="evidoc-status pass">PASS</span> |

</div>

</div>

El generador identifica cada caso por su nombre completo (suite y caso) cuando está disponible. Si un resultado antiguo solo contiene el nombre corto, se asocia con un único nombre completo coincidente cuando no hay ambigüedad. Selecciona el resultado completo más reciente por fecha de finalización. Conserva los casos no reejecutados, los JSON y las capturas de intentos previos. Actualiza los documentos con el mismo nombre en la carpeta de reportes.

!!! warning "El filtrado utiliza el último intento"
    Si TC-02 pasó en una primera ejecución pero falló en la siguiente, `--exclude-status FAIL` lo excluye. No recupera un PASS viejo. El manifiesto refleja exclusivamente la selección actual. Los PDF o DOCX preexistentes que ya no estén seleccionados no se eliminan automáticamente.

!!! note "Casos verdaderamente distintos"
    Dos casos con nombres completos diferentes pero con el mismo nombre de archivo seguro todavía se rechazan para evitar sobrescribir evidencias de otra prueba. Usa nombres de caso únicos en el destino.

## Manifiesto para cargar archivos

```json
{
  "tests": [
    {
      "name": "TC036",
      "files": ["/ruta/absoluta/TC036.pdf", "/ruta/absoluta/caratula.pdf"]
    }
  ]
}
```

Las rutas son absolutas y deben seguir accesibles para la herramienta que las carga. `Attach File` registra el archivo original; no lo copia ni lo incrusta. Las capturas aparecen hasta dos por página con su descripción y proporciones conservadas.

## ¿Cuándo usar merge?

Utiliza [merge](cli.md#merge-resultados-de-varias-carpetas-opcional) solo si necesitas combinar metadatos de directorios diferentes. El índice apunta a los JSON originales; conserva esas carpetas.

[Comandos y opciones](cli.md) · [Configuración](../primeros-pasos/configuracion-basica.md) · [Solución de problemas](../operacion/troubleshooting.md)
