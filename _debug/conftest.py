import builtins
from collections.abc import Generator
import contextlib
import os
from pathlib import Path
import sys
from unittest import mock

import pytest as pt

from _debug import position as position

SAMPLE_DIR = "test_samples"
TEST_DATA_DIR = "test_data"


@pt.fixture(autouse=True)
def reset_modules() -> None:
    for key in list(sys.modules.keys()):
        if key.startswith(SAMPLE_DIR):
            del sys.modules[key]


@pt.fixture
def test_sample_dir() -> Generator[None]:
    os.chdir(Path.cwd() / SAMPLE_DIR)
    with mock.patch("_debug.position.cwd", Path.cwd()):  # mypy: ignore[call-overload]
        yield
    os.chdir(Path.cwd() / "..")


@pt.fixture(autouse=True)
def uninstall_from_builtins() -> Generator[None]:
    assert not hasattr(builtins, "dbg")
    yield
    with contextlib.suppress(AttributeError):
        del builtins.dbg  # mypy: ignore[attr-defined]  # ty: ignore[missing-attribute]
