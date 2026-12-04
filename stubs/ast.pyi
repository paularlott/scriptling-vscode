"""
Scriptling ast Library - Type stubs for IntelliSense support.

Safe evaluation of Python literals. Only literal_eval is provided: there are
no syntax tree classes, parse() or dump().
"""

from typing import Any, Union


def literal_eval(node_or_string: Union[str, bytes]) -> Any:
    """
    Safely evaluate a string holding a Python literal.

    Accepts only literals: str and bytes, int and float, True, False, None,
    and tuples, lists, dicts and sets of them (set() for an empty set), with
    unary + and - on numbers. Nothing in the text is ever looked up, called
    or executed.

    Parameters:
        node_or_string  The text to convert (str, or UTF-8 bytes)

    Returns:
        The value the literal spells.

    Raises:
        ValueError   The text is not a literal ("malformed node or string")
        SyntaxError  The text does not parse, or is not a single expression
        TypeError    A dict key or set member is unhashable

    Example:
        import ast
        config = ast.literal_eval("{'retries': 3, 'hosts': ('a', 'b')}")
    """
    ...
