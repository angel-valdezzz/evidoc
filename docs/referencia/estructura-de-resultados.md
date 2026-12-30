# Estructura de resultados

## Directorios

```text
results/
└── run-<run_id>/
    └── test-<test_id>/
        ├── result.json
        └── artifacts/
            └── screenshot-....png
```

Tras `evidoc merge`, el directorio final contiene `merged-results.json`. Cada entrada apunta a un `result.json` de las carpetas originales; estas deben seguir disponibles. `build` acepta tanto este índice como la estructura normal mostrada arriba.

Los archivos registrados mediante `Attach File` tienen `external: true` y `path` absoluto. EviDoc no los copia. El nombre completo `test_case.full_name` identifica el mismo caso entre ejecuciones y puede faltar en resultados de versiones anteriores, que se comparan por nombre. Si un nombre corto antiguo coincide con un único nombre completo moderno, se considera el mismo caso; si hay varias coincidencias, se conservan separados. `generated_at` permite elegir el resultado completo más reciente para ese identificador lógico. Un `test_id` sigue identificando un intento individual y los intentos previos no se eliminan.

## Contrato JSON

Campos principales:

- `schema_version`
- `run_id`
- `test_id`
- `generated_at`
- `test_case`
- `steps`
- `artifacts`

## Ejemplo de resultado

```json
{
  "schema_version": "1.0.0",
  "run_id": "run_20260411_170300",
  "test_id": "login_valid_user",
  "generated_at": "2026-04-11T23:03:17Z",
  "test_case": {
    "name": "User can sign in with valid credentials",
    "status": "PASS",
    "duration": 12.481,
    "application": "Evidence Portal",
    "requirement": "AUTH-LOGIN-001",
    "tags": ["smoke", "auth", "ui"]
  },
  "steps": [
    {
      "title": "Open login page",
      "status": "PASS",
      "logs": [
        {
          "level": "INFO",
          "message": "Navigated to /login",
          "timestamp": "2026-04-11T23:03:06Z"
        }
      ],
      "artifact_ids": ["art_login_page"]
    }
  ],
  "artifacts": [
    {
      "id": "art_login_page",
      "type": "image",
      "path": "artifacts/login-page.png",
      "title": "Login page before submission",
      "description": "Initial state of the authentication form."
    }
  ]
}
```

## Cómo leer el modelo

| Seccion | Significado |
| --- | --- |
| `test_case` | Metadatos globales de la prueba |
| `steps` | Narrativa secuencial de la ejecucion |
| `logs` | Mensajes asociados al paso actual |
| `artifact_ids` | Vinculo entre paso y evidencia adjunta |
| `artifacts` | Catalogo total de adjuntos |
