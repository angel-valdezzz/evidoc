# Estructura de resultados

## Directorios

=== "Capturas en disco (file)"

    ```text title="metadata/"
    metadata/
    └── run-<run_id>/
        └── test-<test_id>/
            ├── result.json
            └── artifacts/
                └── screenshot-....png
    ```

=== "Capturas en JSON (base64)"

    ```text title="metadata/"
    metadata/
    └── run-<run_id>/
        └── test-<test_id>/
            └── result.json
    ```

    Los bytes PNG codificados se guardan en `artifacts[].data` del resultado.

=== "Índice de merge"

    ```text title="metadata combinada/"
    metadata/
    └── merged-results.json
    ```

    El índice referencia los `result.json` originales; conserva los directorios originales.

=== "Reportes"

    ```text title="reports/"
    reports/
    ├── TC036.pdf
    ├── TC036.docx
    └── upload-manifest.json
    ```

## Identificadores de los resultados

| Campo | Significado |
| --- | --- |
| `schema_version` | Versión del contrato, actualmente `1.0.0`. |
| `run_id` | Identificador del conjunto de resultados. |
| `test_id` | Identificador único de un intento individual. |
| `generated_at` | Fecha de finalización en UTC. |
| `test_case.full_name` | Nombre completo (suite y caso) cuando está disponible. |

EviDoc utiliza el nombre completo para identificar el mismo caso entre ejecuciones. Si un resultado antiguo solo tiene nombre corto y coincide con un único nombre completo, se asocia a ese caso. Si hay ambigüedad, se mantienen separados. El último resultado completo se elige por `generated_at`.

## Contrato JSON

```json title="result.json · ejemplo" hl_lines="5-12 18 23-25" linenums="1"
{
  "schema_version": "1.0.0",
  "run_id": "run_20260411_170300",
  "test_id": "login_valid_user",
  "generated_at": "2026-04-11T23:03:17Z",
  "test_case": {
    "name": "Validar acceso",
    "full_name": "Login.Validar acceso",
    "status": "PASS",
    "duration": 12.481,
    "tags": ["smoke"]
  },
  "steps": [
    {
      "title": "Abrir inicio de sesión",
      "status": "PASS",
      "logs": [],
      "artifact_ids": ["art_login_page"]
    }
  ],
  "artifacts": [
    {
      "id": "art_login_page",
      "type": "image",
      "path": "artifacts/login-page.png",
      "title": "Inicio de sesión",
      "description": "Pantalla antes de autenticar"
    }
  ]
}
```

<div class="evidoc-pipeline" markdown>

<div markdown>

:material-clipboard-text-outline: **test_case**

Nombre, estado, duración y contexto.

</div>

<div markdown>

:material-format-list-checks: **steps**

Pasos, estados, logs e identificadores de artefactos.

</div>

<div markdown>

:material-folder-image: **artifacts**

Capturas y archivos. Cada `id` enlaza elementos del resultado.

</div>

</div>

Los archivos registrados con `Attach File` utilizan `external: true` y una ruta absoluta; el motor no los copia. Las capturas en disco utilizan rutas relativas al resultado, mientras que `base64` almacena el dato directamente.

[Manifiesto y reejecuciones](../guias/reportes-y-salidas.md){ .md-button }
