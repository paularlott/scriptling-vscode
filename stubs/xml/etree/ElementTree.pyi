"""
Scriptling xml.etree.ElementTree Library - Type stubs for IntelliSense support.

Python's element tree API for XML, without file access: parse() and
ElementTree.write() take file-like objects (io.StringIO, or anything with
read() / write()), never paths. DTD entity declarations are never expanded.
"""

from typing import Any, Dict, Iterable, Iterator, List, Optional, Union, overload


class ParseError(SyntaxError):
    """Raised for XML that is not well-formed; a subclass of SyntaxError."""
    ...


class Element:
    """
    An XML element: a tag, an attribute dict, text, tail and children.

    Example:
        import xml.etree.ElementTree as ET
        root = ET.Element("list", {"kind": "todo"})
        item = ET.SubElement(root, "item", id="1")
        item.text = "write docs"
    """

    tag: str
    """The element name ("{uri}name" for a namespaced element)."""

    attrib: Dict[str, str]
    """The attributes."""

    text: Optional[str]
    """Text before the first child, or None."""

    tail: Optional[str]
    """Text after this element's end tag, or None."""

    def __init__(self, tag: str, attrib: Dict[str, str] = {}, **extra: str) -> None: ...

    def get(self, key: str, default: Any = None) -> Any:
        """An attribute's value, or default."""
        ...

    def set(self, key: str, value: str) -> None:
        """Set an attribute."""
        ...

    def keys(self) -> List[str]:
        """The attribute names, in document order."""
        ...

    def items(self) -> List[tuple]:
        """The (name, value) attribute pairs, in document order."""
        ...

    def append(self, subelement: "Element") -> None:
        """Add a child at the end."""
        ...

    def extend(self, elements: Iterable["Element"]) -> None:
        """Add children at the end."""
        ...

    def insert(self, index: int, subelement: "Element") -> None:
        """Insert a child before index."""
        ...

    def remove(self, subelement: "Element") -> None:
        """Remove a child (ValueError if it is not one)."""
        ...

    def clear(self) -> None:
        """Remove children and attributes, and set text and tail to None."""
        ...

    def makeelement(self, tag: str, attrib: Dict[str, str]) -> "Element":
        """A new element with this tag and attributes (not attached)."""
        ...

    def find(self, path: str, namespaces: Optional[Dict[str, str]] = None) -> Optional["Element"]:
        """The first element matching an ElementPath expression, or None."""
        ...

    def findall(self, path: str, namespaces: Optional[Dict[str, str]] = None) -> List["Element"]:
        """All elements matching an ElementPath expression."""
        ...

    def iterfind(self, path: str, namespaces: Optional[Dict[str, str]] = None) -> Iterator["Element"]:
        """An iterator over the elements matching an ElementPath expression."""
        ...

    def findtext(self, path: str, default: Any = None, namespaces: Optional[Dict[str, str]] = None) -> Any:
        """The text of the first match ("" if it has none), or default."""
        ...

    def iter(self, tag: Optional[str] = None) -> Iterator["Element"]:
        """This element and its descendants in document order, optionally only those with tag."""
        ...

    def itertext(self) -> Iterator[str]:
        """The text and tails inside the element, in document order."""
        ...

    def __len__(self) -> int: ...

    @overload
    def __getitem__(self, index: int) -> "Element": ...
    @overload
    def __getitem__(self, index: slice) -> List["Element"]: ...

    def __setitem__(self, index: int, element: "Element") -> None: ...

    def __delitem__(self, index: int) -> None: ...

    def __iter__(self) -> Iterator["Element"]: ...


def SubElement(parent: Element, tag: str, attrib: Dict[str, str] = {}, **extra: str) -> Element:
    """Create an element, append it to parent and return it."""
    ...


class ElementTree:
    """
    A whole document: a root element (or a file-like object to parse).
    """

    def __init__(self, element: Optional[Element] = None, file: Any = None) -> None: ...

    def getroot(self) -> Optional[Element]:
        """The root element."""
        ...

    def find(self, path: str, namespaces: Optional[Dict[str, str]] = None) -> Optional[Element]: ...

    def findall(self, path: str, namespaces: Optional[Dict[str, str]] = None) -> List[Element]: ...

    def iterfind(self, path: str, namespaces: Optional[Dict[str, str]] = None) -> Iterator[Element]: ...

    def findtext(self, path: str, default: Any = None, namespaces: Optional[Dict[str, str]] = None) -> Any: ...

    def iter(self, tag: Optional[str] = None) -> Iterator[Element]: ...

    def write(
        self,
        file_or_filename: Any,
        encoding: Optional[str] = None,
        xml_declaration: Optional[bool] = None,
        default_namespace: None = None,
        method: Optional[str] = None,
        *,
        short_empty_elements: bool = True,
    ) -> None:
        """
        Serialize the document and pass it to file.write(). file must be a
        file-like object (a path is a TypeError: there is no file access).
        With encoding="unicode" it is given a str, otherwise bytes.
        """
        ...


def fromstring(text: Union[str, bytes], parser: None = None) -> Element:
    """
    Parse an XML document and return its root element.

    Raises ParseError for malformed XML (including references to entities
    declared in a DTD, which are never expanded).
    """
    ...


def XML(text: Union[str, bytes], parser: None = None) -> Element:
    """Parse an XML document and return its root element (same as fromstring)."""
    ...


def fromstringlist(sequence: Iterable[Union[str, bytes]], parser: None = None) -> Element:
    """Parse a document given in pieces."""
    ...


def tostring(
    element: Element,
    encoding: Optional[str] = None,
    method: Optional[str] = None,
    *,
    xml_declaration: Optional[bool] = None,
    default_namespace: None = None,
    short_empty_elements: bool = True,
) -> Any:
    """
    Serialize an element: a str with encoding="unicode", else bytes
    ("us-ascii" by default, also "utf-8" and "iso-8859-1"). method is
    "xml", "html" or "text".
    """
    ...


def tostringlist(
    element: Element,
    encoding: Optional[str] = None,
    method: Optional[str] = None,
    *,
    xml_declaration: Optional[bool] = None,
    default_namespace: None = None,
    short_empty_elements: bool = True,
) -> List[Any]:
    """tostring() as a one-item list."""
    ...


def parse(source: Any, parser: None = None) -> ElementTree:
    """
    Parse a document from a file-like object with read() (io.StringIO, for
    example). A path is a TypeError: read the file with os.read_file() and
    use fromstring() instead.
    """
    ...


def indent(tree: Union[Element, ElementTree], space: str = "  ", level: int = 0) -> None:
    """Indent a tree in place so tostring() puts each element on its own line."""
    ...


def iselement(element: Any) -> bool:
    """Whether the value is an Element."""
    ...
