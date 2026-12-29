"""
tests/test_packaging.py
=======================
Checks that pyproject.toml describes a buildable package that matches main.py.

The CI "Build Artifacts" job runs "python -m build", which needs this file.
Skipped on Python older than 3.11, which has no tomllib in the standard library.
"""

from pathlib import Path

import pytest

import main

tomllib = pytest.importorskip("tomllib")

PYPROJECT = Path(__file__).resolve().parent.parent / "pyproject.toml"


def load_config() -> dict:
    assert PYPROJECT.is_file(), "python -m build needs pyproject.toml"
    return tomllib.loads(PYPROJECT.read_text(encoding="utf-8"))


def test_declares_build_backend():
    config = load_config()
    assert config["build-system"]["build-backend"] == "setuptools.build_meta"


def test_packages_only_the_main_module():
    config = load_config()
    assert config["tool"]["setuptools"]["py-modules"] == ["main"]


def test_version_comes_from_app_version():
    config = load_config()
    assert "version" in config["project"]["dynamic"]
    source = config["tool"]["setuptools"]["dynamic"]["version"]["attr"]
    module_name, attribute = source.split(".")
    assert module_name == main.__name__
    assert getattr(main, attribute) == main.APP_VERSION


def test_gui_command_points_at_a_real_function():
    config = load_config()
    module_name, function = config["project"]["gui-scripts"]["binlang"].split(":")
    assert module_name == main.__name__
    assert callable(getattr(main, function))
