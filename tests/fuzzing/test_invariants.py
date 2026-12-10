"""Suite base de fuzzing e invariantes para el backend Python compilado de Quod."""

from pathlib import Path
import pytest

TARGET_PYTHON = Path(__file__).resolve().parents[2] / "_target" / "python"


def test_target_directory_placeholder():
    if not TARGET_PYTHON.exists():
        pytest.skip("Ejecuta `clerk build` para generar _target/python antes del fuzzing.")
    assert TARGET_PYTHON.is_dir()
