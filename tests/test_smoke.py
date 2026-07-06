"""Smoke test: the euler package and its submodules import cleanly."""
import importlib

import pytest


@pytest.mark.parametrize("mod", ["euler", "euler.numbers", "euler.sequences",
                                  "euler.digits", "euler.arrays"])
def test_module_imports(mod):
    assert importlib.import_module(mod) is not None
