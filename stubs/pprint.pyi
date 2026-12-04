"""
Scriptling pprint Library - Type stubs for IntelliSense support.

Pretty-print nested data structures. The layout matches Python's pprint
(CPython 3.15) character for character: containers wider than the line are
split one item per line, dicts are sorted by key unless sort_dicts=False,
long strings and bytes are split into adjacent literals, nesting deeper than
depth shows as [...], and a container inside itself as
<Recursion on list with id=...>.
"""

from typing import Any, Optional


def pprint(
    object: Any,
    stream: Optional[Any] = None,
    indent: int = 1,
    width: int = 80,
    depth: Optional[int] = None,
    *,
    compact: bool = False,
    expand: bool = False,
    sort_dicts: bool = True,
    underscore_numbers: bool = False,
) -> None:
    """
    Write the formatted value and a newline to stream.

    Parameters:
        object              The value to print
        stream              Standard output when None, otherwise any object with
                            a write() method (io.StringIO, sys.stderr)
        indent              Extra spaces per nesting level
        width               The line width to fit in
        depth               Levels of nesting to show (None for all)
        compact             Pack several short items onto each line
        expand              Open and close each split container on its own line,
                            like json.dumps(indent=...); not with compact
        sort_dicts          Sort dict entries by key
        underscore_numbers  Group integer digits with underscores

    Raises:
        ValueError for indent < 0, width == 0, depth <= 0, or compact with expand.

    Example:
        import pprint
        pprint.pprint({"b": [1, 2], "a": "x"})   # {'a': 'x', 'b': [1, 2]}
    """
    ...


def pformat(
    object: Any,
    indent: int = 1,
    width: int = 80,
    depth: Optional[int] = None,
    *,
    compact: bool = False,
    expand: bool = False,
    sort_dicts: bool = True,
    underscore_numbers: bool = False,
) -> str:
    """
    Return the formatted value as a string, without a trailing newline.

    Takes the same options as pprint().

    Example:
        import pprint
        print(pprint.pformat(list(range(30)), compact=True, width=40))
    """
    ...


def pp(object: Any, *args: Any, sort_dicts: bool = False, **kwargs: Any) -> None:
    """
    pprint() with dicts kept in insertion order.

    Example:
        import pprint
        pprint.pp({"b": 1, "a": 2})   # {'b': 1, 'a': 2}
    """
    ...


def saferepr(object: Any) -> str:
    """
    The one-line form: repr() with dict keys sorted and recursion shown as
    <Recursion on list with id=...>.
    """
    ...


def isreadable(object: Any) -> bool:
    """
    Whether saferepr(object) is valid Python source for the value: False for
    recursive values and for values whose repr starts with '<'.
    """
    ...


def isrecursive(object: Any) -> bool:
    """Whether the value contains itself."""
    ...


class PrettyPrinter:
    """
    A printer holding a set of pprint options.

    Example:
        import pprint
        pp = pprint.PrettyPrinter(indent=2, width=40)
        text = pp.pformat({"key": list(range(20))})
    """

    def __init__(
        self,
        indent: int = 1,
        width: int = 80,
        depth: Optional[int] = None,
        stream: Optional[Any] = None,
        *,
        compact: bool = False,
        expand: bool = False,
        sort_dicts: bool = True,
        underscore_numbers: bool = False,
    ) -> None: ...

    def pprint(self, object: Any) -> None:
        """Write the formatted value and a newline to the printer's stream."""
        ...

    def pformat(self, object: Any) -> str:
        """Return the formatted value."""
        ...

    def isreadable(self, object: Any) -> bool:
        """Whether the formatted value is readable by eval() and not recursive."""
        ...

    def isrecursive(self, object: Any) -> bool:
        """Whether the value contains itself."""
        ...
