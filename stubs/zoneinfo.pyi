"""
Scriptling zoneinfo Library - Type stubs for IntelliSense support.

IANA time zones for datetime. Zone data comes from the host's time zone
database; available_timezones(), TZPATH, from_file() and the cache methods
are not provided.
"""

from datetime import datetime, timedelta, tzinfo
from typing import Optional


class ZoneInfoNotFoundError(KeyError):
    """Raised when no zone has the key (or the host has no time zone database)."""
    ...


class ZoneInfo(tzinfo):
    """
    The IANA time zone with the given key, for use as a datetime tzinfo.

    Raises ZoneInfoNotFoundError for an unknown key, and ValueError for a key
    that is not a valid zone name (an absolute path, '..', backslashes, ...).

    Example:
        from datetime import datetime
        from zoneinfo import ZoneInfo
        dt = datetime(2026, 7, 1, 12, tzinfo=ZoneInfo("Europe/London"))
        dt.isoformat()   # '2026-07-01T12:00:00+01:00'
    """

    key: str
    """The zone's key, e.g. 'Europe/London'."""

    def __init__(self, key: str) -> None: ...

    def utcoffset(self, dt: Optional[datetime]) -> Optional[timedelta]:
        """The offset from UTC at dt's wall time (None for None)."""
        ...

    def dst(self, dt: Optional[datetime]) -> Optional[timedelta]:
        """The daylight saving adjustment at dt's wall time (None for None)."""
        ...

    def tzname(self, dt: Optional[datetime]) -> Optional[str]:
        """The zone's abbreviation at dt's wall time, e.g. 'BST' (None for None)."""
        ...

    def fromutc(self, dt: datetime) -> datetime:
        """The datetime in this zone of the instant whose UTC wall time dt holds."""
        ...
