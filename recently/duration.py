# Copyright (c) 2026 microconsortium

"""Duration constants, datetime boundaries and conversion helpers."""

from datetime import UTC, date, datetime, timedelta
from typing import Final
from zoneinfo import ZoneInfo

__all__ = (
    "DATE_MAX",
    "DATE_MIN",
    "HOUR",
    "MINUTE",
    "NAIVE_DATETIME_MAX",
    "NAIVE_DATETIME_MIN",
    "SAFE_AWARE_DATETIME_MAX",
    "SAFE_AWARE_DATETIME_MIN",
    "SECOND",
    "Z",
    "hours",
    "minutes",
    "seconds",
)

HOUR: Final[timedelta] = timedelta(hours=1)
MINUTE: Final[timedelta] = timedelta(minutes=1)
SECOND: Final[timedelta] = timedelta(seconds=1)
Z: Final[timedelta] = timedelta(seconds=0)
SAFE_AWARE_DATETIME_MAX: Final[datetime] = datetime.max.replace(
    tzinfo=ZoneInfo("Etc/GMT-14"),
).astimezone(UTC)
NAIVE_DATETIME_MAX: Final[datetime] = datetime.max  # ruff: ignore[datetime-min-max]
DATE_MAX: Final[date] = date.max
SAFE_AWARE_DATETIME_MIN: Final[datetime] = datetime.min.replace(
    tzinfo=ZoneInfo("Etc/GMT+12"),
).astimezone(UTC)
NAIVE_DATETIME_MIN: Final[datetime] = datetime.min  # ruff: ignore[datetime-min-max]
DATE_MIN: Final[date] = date.min


def hours(delta: timedelta) -> float:
    """Convert a timedelta to hours.

    Returns:
        The duration expressed as hours.

    """
    return delta / HOUR


def minutes(delta: timedelta) -> float:
    """Convert a timedelta to minutes.

    Returns:
        The duration expressed as minutes.

    """
    return delta / MINUTE


def seconds(delta: timedelta) -> float:
    """Convert a timedelta to seconds.

    Returns:
        The duration expressed as seconds.

    """
    return delta / SECOND
