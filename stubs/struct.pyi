"""
Scriptling struct Library - Type stubs for IntelliSense support.

Convert between values and packed binary data described by a format string,
as Python's struct module does. pack_into is not available (Scriptling has
no bytearray), and integers are 64-bit.
"""

from typing import Any, Iterator, Tuple, Union

_Format = Union[str, bytes]


class error(Exception):
    """Raised for a bad format, the wrong number of values or a value out of range."""
    ...


def pack(format: _Format, *values: Any) -> bytes:
    """
    Pack values into bytes as the format describes.

    Example:
        struct.pack("<hI", -2, 7)   # b'\\xfe\\xff\\x07\\x00\\x00\\x00'
    """
    ...


def unpack(format: _Format, buffer: bytes) -> Tuple[Any, ...]:
    """
    Unpack a buffer of exactly calcsize(format) bytes into a tuple.

    Example:
        struct.unpack("<hI", data)   # (-2, 7)
    """
    ...


def unpack_from(format: _Format, buffer: bytes, offset: int = 0) -> Tuple[Any, ...]:
    """
    Unpack calcsize(format) bytes starting at offset (negative counts from
    the end) from a buffer that may be longer.
    """
    ...


def iter_unpack(format: _Format, buffer: bytes) -> Iterator[Tuple[Any, ...]]:
    """
    Iterate over consecutive records; the buffer's length must be a multiple
    of calcsize(format).
    """
    ...


def calcsize(format: _Format) -> int:
    """
    The size in bytes of the struct a format describes.

    Example:
        struct.calcsize("<hI")   # 6
        struct.calcsize("@hI")   # 8 (native alignment)
    """
    ...


class Struct:
    """A compiled struct format."""

    format: str
    """The format string."""

    size: int
    """The size in bytes of the struct."""

    def __init__(self, format: _Format) -> None: ...

    def pack(self, *values: Any) -> bytes:
        """Pack values into bytes."""
        ...

    def unpack(self, buffer: bytes) -> Tuple[Any, ...]:
        """Unpack a buffer of exactly size bytes."""
        ...

    def unpack_from(self, buffer: bytes, offset: int = 0) -> Tuple[Any, ...]:
        """Unpack size bytes starting at offset."""
        ...

    def iter_unpack(self, buffer: bytes) -> Iterator[Tuple[Any, ...]]:
        """Iterate over consecutive records of size bytes."""
        ...
