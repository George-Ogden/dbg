import contextlib
import inspect
import sys
from typing import TYPE_CHECKING, TypeVar, TypeVarTuple, overload

from .code import display_codes
from .config import CONFIG
from .file import FileWrapper
from .format import pprint
from .position import display_position

T = TypeVar("T")
Ts = TypeVarTuple("Ts")


@overload
def dbg(**keyword_values: object) -> None: ...


@overload
def dbg(value: T, /, **keyword_values: object) -> T: ...


@overload
def dbg(*values: *Ts, **keyword_values: object) -> tuple[*Ts]: ...


def dbg(*values: object, **keyword_values: object) -> object:
    """Write an appropriate debugging message to the stderr for each expression.
    The value is returned (one argument)
    or values are returned as a tuple (zero or multiple arguments).
    """
    num_args = len(values)
    frame = inspect.currentframe()
    if frame is not None:
        frame = frame.f_back
    try:
        with FileWrapper.lock(sys.stderr) as file_wrapper:
            style = CONFIG.style if file_wrapper.supports_color else None
            position = display_position(frame, style=style)
            if num_args == 0 and not keyword_values:
                print(position, file=sys.stderr)
            else:
                codes = display_codes(frame, num_codes=num_args, style=style)
                for (code, symbol), value in zip(codes, values, strict=True):
                    prefix = f"{position} {code} {symbol} "
                    pprint(
                        value,
                        prefix=prefix,
                        style="config",
                        indent="config",
                        width="auto",
                        file="upper",  # mypy: ignore[arg-type]  # ty: ignore[invalid-argument-type]
                        conversion="repr",
                    )
                for name, value in keyword_values.items():
                    prefix = f"{position} {name} = "
                    pprint(
                        value,
                        prefix=prefix,
                        style="config",
                        indent="config",
                        width="auto",
                        file="upper",  # mypy: ignore[arg-type]  # ty: ignore[invalid-argument-type]
                        conversion="repr",
                    )
    finally:
        del frame
    return _optimized_dbg(*values, **keyword_values)


def _optimized_dbg(*args: object, **kwargs: object) -> object:
    match args:
        case []:
            return None
        case [value]:
            return value
        case _:
            return args


if not __debug__ and not TYPE_CHECKING:

    def dbg(*values: object) -> object:
        with contextlib.suppress(ValueError):
            [value] = values
            return value
        return values
