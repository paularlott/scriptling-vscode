"""
Scriptling traceback Library - Type stubs for IntelliSense support.

Format and print exceptions. Scriptling exceptions record no stack frames
(e.__traceback__ is always None), so an exception formats as CPython formats
one without a traceback: "Type: message", with no "Traceback (most recent
call last):" header or File lines. Chained exceptions (__cause__ from
`raise ... from err`, __context__ from raising inside an except block) print
first, with Python's separator lines. limit is accepted and ignored.
"""

from typing import Any, Optional


def format_exc(limit: Optional[int] = None, chain: bool = True) -> str:
    """
    The exception being handled by the enclosing except block, as a string.

    Outside an except block returns 'NoneType: None\\n'. A function called
    from an except block sees the exception only when the block is at the top
    level of the script or the function is defined inside it; otherwise pass
    the exception and use format_exception(e).

    Example:
        import traceback
        try:
            int("x")
        except ValueError:
            text = traceback.format_exc()
            # "ValueError: invalid literal for int() with base 10: 'x'\\n"
    """
    ...


def print_exc(limit: Optional[int] = None, file: Optional[Any] = None, chain: bool = True) -> None:
    """
    Write format_exc() to file: standard error when None, otherwise any object
    with a write() method (io.StringIO, sys.stderr).
    """
    ...


def format_exception(
    exc: Any,
    /,
    value: Any = ...,
    tb: Any = ...,
    limit: Optional[int] = None,
    chain: bool = True,
) -> list[str]:
    """
    Format an exception as a list of strings, each ending in a newline.

    Takes the exception itself, or Python's older (type, value, tb) triple
    (value and tb must be given together).

    Example:
        import traceback
        try:
            try:
                1 / 0
            except ZeroDivisionError as e:
                raise RuntimeError("failed") from e
        except RuntimeError as e:
            lines = traceback.format_exception(e)
            # ['ZeroDivisionError: division by zero\\n',
            #  '\\nThe above exception was the direct cause of the following exception:\\n\\n',
            #  'RuntimeError: failed\\n']
    """
    ...


def format_exception_only(exc: Any, /, value: Any = ...) -> list[str]:
    """
    The exception's own line, 'Type: message\\n' (or 'Type\\n' when the
    message is empty), in a list.
    """
    ...


def print_exception(
    exc: Any,
    /,
    value: Any = ...,
    tb: Any = ...,
    limit: Optional[int] = None,
    file: Optional[Any] = None,
    chain: bool = True,
) -> None:
    """Write format_exception() to file (standard error when None)."""
    ...


def extract_tb(tb: None, limit: Optional[int] = None) -> list[Any]:
    """The frames of a traceback: always [] (Scriptling exceptions have no traceback)."""
    ...


def format_tb(tb: None, limit: Optional[int] = None) -> list[str]:
    """The formatted frames of a traceback: always []."""
    ...


def print_tb(tb: None, limit: Optional[int] = None, file: Optional[Any] = None) -> None:
    """Print a traceback's frames: prints nothing."""
    ...
