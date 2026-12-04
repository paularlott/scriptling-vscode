"""
Scriptling xml Library - Type stubs for IntelliSense support.

`import xml` is the dict-based scriptling.xml library (loads/dumps). The
element tree API is xml.etree.ElementTree.
"""


def loads(content: str) -> dict:
    """
    Parse an XML string into a nested dict.

    Element tags become dict keys, attributes become @-prefixed keys,
    repeated elements become lists, and text alongside attributes/children
    uses #text.
    """
    ...


def dumps(data: dict, *, indent: str = "") -> str:
    """
    Format a dict into an XML string. The dict should have a single root key.
    """
    ...
