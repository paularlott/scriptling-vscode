"""
Scriptling sqlite3 Library - Type stubs for IntelliSense support.

Python's sqlite3 (DB-API 2.0) module, built on the SQLite database plugin
(scriptling.sqlite). It exists only where that plugin is loaded (compiled in
or as an external plugin). Database files must be inside the host's allowed
paths; ":memory:" is always allowed.
"""

from typing import Any, Callable, Dict, Iterable, Iterator, List, Mapping, Optional, Sequence, Tuple, Type, Union

apilevel: str
"""DB-API level, "2.0"."""
paramstyle: str
"""Parameter style, "qmark" (also :name for dict parameters)."""
threadsafety: int
version: str
version_info: Tuple[int, int, int]
sqlite_version: str
"""Version of the SQLite library the plugin uses, e.g. "3.54.1"."""
sqlite_version_info: Tuple[int, int, int]
PARSE_DECLTYPES: int
"""Accepted by connect(detect_types=...); type detection is not performed."""
PARSE_COLNAMES: int
"""Accepted by connect(detect_types=...); type detection is not performed."""

_Parameters = Union[Sequence[Any], Mapping[str, Any]]


class Warning(Exception): ...


class Error(Exception):
    sqlite_errorcode: int
    """SQLite extended result code (set on errors from SQLite)."""
    sqlite_errorname: str
    """SQLite result code name, e.g. "SQLITE_CONSTRAINT_UNIQUE"."""


class InterfaceError(Error): ...


class DatabaseError(Error): ...


class DataError(DatabaseError): ...


class OperationalError(DatabaseError):
    """Missing tables, syntax errors, locked or unopenable databases."""
    ...


class IntegrityError(DatabaseError):
    """Constraint violations (UNIQUE, NOT NULL, FOREIGN KEY, CHECK)."""
    ...


class InternalError(DatabaseError): ...


class ProgrammingError(DatabaseError):
    """API misuse: wrong number of parameters, closed objects, two statements in execute()."""
    ...


class NotSupportedError(DatabaseError): ...


class Row:
    """A row with index access and case-insensitive access by column name."""

    def __init__(self, cursor: "Cursor", values: Tuple[Any, ...]) -> None: ...
    def keys(self) -> List[str]:
        """Column names."""
        ...
    def __getitem__(self, key: Union[int, str]) -> Any: ...
    def __len__(self) -> int: ...
    def __iter__(self) -> Iterator[Any]: ...


class Cursor:
    """A DB-API cursor. Results are read in full when a statement runs."""

    connection: "Connection"
    arraysize: int
    """Default fetchmany() size (1)."""
    description: Optional[Tuple[Tuple[str, None, None, None, None, None, None], ...]]
    """One 7-tuple per result column; None for statements without columns."""
    rowcount: int
    """Rows changed by the last DML statement, -1 otherwise."""
    lastrowid: Optional[int]
    """Row id of the last row inserted by INSERT/REPLACE through execute()."""
    row_factory: Optional[Callable[["Cursor", Tuple[Any, ...]], Any]]

    def __init__(self, connection: "Connection") -> None: ...

    def execute(self, sql: str, parameters: _Parameters = ()) -> "Cursor":
        """
        Run one statement. parameters is a sequence for ? placeholders or a
        dict for :name placeholders.

        Raises:
            ProgrammingError: Wrong parameters, or more than one statement.
            IntegrityError, OperationalError, ...: Errors from SQLite.
        """
        ...

    def executemany(self, sql: str, seq_of_parameters: Iterable[_Parameters]) -> "Cursor":
        """Run an INSERT/UPDATE/DELETE/REPLACE once per parameter set."""
        ...

    def executescript(self, sql_script: str) -> "Cursor":
        """Commit an open transaction, then run every statement in the script."""
        ...

    def fetchone(self) -> Any:
        """Next row (a tuple unless row_factory is set), or None."""
        ...

    def fetchmany(self, size: Optional[int] = None) -> List[Any]:
        """Up to size rows (default arraysize)."""
        ...

    def fetchall(self) -> List[Any]:
        """All remaining rows."""
        ...

    def close(self) -> None: ...
    def setinputsizes(self, sizes: Any) -> None: ...
    def setoutputsize(self, size: Any, column: Optional[int] = None) -> None: ...
    def __iter__(self) -> Iterator[Any]: ...
    def __next__(self) -> Any: ...


class Connection:
    """
    A connection to a SQLite database.

    INSERT/UPDATE/DELETE/REPLACE open a transaction that lasts until commit()
    or rollback() (Python's default transaction control). Used as a context
    manager it commits on success and rolls back on an exception, without
    closing.
    """

    row_factory: Optional[Callable[[Cursor, Tuple[Any, ...]], Any]]
    """None (tuples), sqlite3.Row, or a factory(cursor, row) callable."""
    text_factory: Any
    isolation_level: Optional[str]
    """"DEFERRED", "IMMEDIATE", "EXCLUSIVE", "" or None (autocommit)."""
    in_transaction: bool
    total_changes: int

    def __init__(
        self,
        database: str,
        timeout: float = 5.0,
        detect_types: int = 0,
        isolation_level: Optional[str] = "DEFERRED",
        check_same_thread: bool = True,
        factory: Optional[Any] = None,
        cached_statements: int = 128,
        uri: bool = False,
    ) -> None: ...

    def cursor(self, factory: Optional[Callable[["Connection"], Cursor]] = None) -> Cursor: ...
    def execute(self, sql: str, parameters: _Parameters = ()) -> Cursor: ...
    def executemany(self, sql: str, seq_of_parameters: Iterable[_Parameters]) -> Cursor: ...
    def executescript(self, sql_script: str) -> Cursor: ...
    def commit(self) -> None:
        """Commit the open transaction, if any."""
        ...
    def rollback(self) -> None:
        """Roll back the open transaction, if any."""
        ...
    def close(self) -> None:
        """Close the connection; changes not committed are discarded."""
        ...
    def __enter__(self) -> "Connection": ...
    def __exit__(self, exc_type: Any, exc_value: Any, traceback: Any) -> bool: ...


def connect(
    database: str,
    timeout: float = 5.0,
    detect_types: int = 0,
    isolation_level: Optional[str] = "DEFERRED",
    check_same_thread: bool = True,
    factory: Optional[Type[Connection]] = None,
    cached_statements: int = 128,
    uri: bool = False,
) -> Connection:
    """
    Open a SQLite database (":memory:" for a private in-memory one).

    The file must be inside the host's allowed paths; a path outside them is
    refused exactly as scriptling.sqlite.connect() refuses it. timeout is in
    seconds; uri=True takes "file:" URIs. detect_types, check_same_thread and
    cached_statements are accepted and ignored.
    """
    ...


def complete_statement(statement: str) -> bool:
    """True if the text ends with a complete SQL statement."""
    ...
