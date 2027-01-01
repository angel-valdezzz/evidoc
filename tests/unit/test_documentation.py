from __future__ import annotations

import json
from pathlib import Path

import pytest
from evidoc.documentation import available_documents, resolve_document_path
from evidoc.interfaces.cli.main import app
from typer.testing import CliRunner

pytestmark = pytest.mark.unit


def test_available_documents_lists_robot_library() -> None:
    assert "library" in available_documents()
    assert "manual" in available_documents()


def test_resolve_document_path_returns_bundled_manual_index() -> None:
    path = resolve_document_path("manual")

    assert isinstance(path, Path)
    assert path.exists()
    assert path.name == "index.html"


def test_resolve_document_path_returns_bundled_robot_libdoc() -> None:
    path = resolve_document_path("library")

    assert isinstance(path, Path)
    assert path.exists()
    assert path.name == "robot-library.html"


def test_resolve_document_path_rejects_unknown_document() -> None:
    with pytest.raises(ValueError):
        resolve_document_path("missing-doc")


def test_cli_lists_only_current_commands_and_document_names() -> None:
    runner = CliRunner()
    help_text = runner.invoke(app, ["--help"])
    docs_text = runner.invoke(app, ["docs"])
    assert help_text.exit_code == docs_text.exit_code == 0
    assert "build" in help_text.stdout and "merge" in help_text.stdout
    assert "generate" not in help_text.stdout
    assert "Available targets: library, manual" in docs_text.stdout


def test_bundled_libdoc_has_rendered_spanish_documentation() -> None:
    library_path = resolve_document_path("library")
    manual_path = resolve_document_path("manual").parent / "robot-library.html"

    def read_spec(path: Path) -> dict:
        html = path.read_text(encoding="utf-8")
        spec = next(line for line in html.splitlines() if line.strip().startswith("libdoc = "))
        return json.loads(spec.strip().removeprefix("libdoc = ").rstrip(";"))

    spec = read_spec(library_path)
    bundled = read_spec(manual_path)
    assert spec["doc"] == bundled["doc"]
    assert spec["keywords"] == bundled["keywords"]
    assert "Instalación y configuración" in spec["doc"]
    assert "<h" in spec["doc"] and "<pre" in spec["doc"]
    assert "*** Settings ***" in spec["doc"]
    assert "*** Test Cases ***" in spec["doc"]
    assert len(spec["keywords"]) == 9
    for doc in [spec["doc"], *(keyword["doc"] for keyword in spec["keywords"])]:
        assert "&lt;p&gt;" not in doc and "&lt;h2&gt;" not in doc
        assert "<pre" in doc
    for keyword in spec["keywords"]:
        assert "Argumentos" in keyword["doc"]
        assert "Ejemplo" in keyword["doc"]
        assert "Retorno" in keyword["doc"]
        assert "*** Keywords ***" in keyword["doc"]
