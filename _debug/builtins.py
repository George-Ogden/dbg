import builtins
import contextlib

from .debug import dbg


def install() -> None:
    builtins.dbg = dbg  # mypy: ignore [attr-defined]  # ty: ignore[missing-attribute]


def uninstall() -> None:
    with contextlib.suppress(AttributeError):
        del builtins.dbg  # mypy: ignore [attr-defined]  # ty: ignore[missing-attribute]
