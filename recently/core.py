# Copyright (c) 2026 microconsortium

"""Helpers for dates, datetimes, timezones and relative shifts."""

from __future__ import annotations

import calendar
from datetime import UTC, date, datetime, timedelta, tzinfo
from typing import Literal, overload

from dateutil.relativedelta import relativedelta

from recently.duration import (
    SAFE_AWARE_DATETIME_MAX,
    SAFE_AWARE_DATETIME_MIN,
    Z,
)

__all__ = (
    "after",
    "ago",
    "first",
    "last",
    "naive_now",
    "now",
    "to_datetime",
    "to_tz",
)


def to_datetime(__date: date, /, tz: tzinfo | None = UTC) -> datetime:
    """Convert a date to a datetime in the requested timezone.

    Returns:
        The datetime at the start of the date.

    """
    return datetime(
        year=__date.year,
        month=__date.month,
        day=__date.day,
        tzinfo=tz,
    )


def now(tz: tzinfo = UTC, /) -> datetime:
    """Return the current datetime in the requested timezone.

    Returns:
        The current timezone-aware datetime.

    """
    return datetime.now(tz=tz)


def today(tz: tzinfo = UTC, /) -> date:
    """Return the current date in the requested timezone.

    Returns:
        The current date.

    """
    return datetime.now(tz=tz).date()


def naive_now(tz: tzinfo = UTC) -> datetime:
    """Return the current datetime without timezone information.

    Returns:
        The current datetime without tzinfo.

    """
    return now(tz).replace(tzinfo=None)


@overload
def ago(
    __from: datetime,
    /,
    delta: timedelta = ...,
    *,
    days: int = ...,
    seconds: int = ...,
    microseconds: int = ...,
    minutes: int = ...,
    hours: int = ...,
    weeks: int = ...,
    months: int = ...,
    years: int = ...,
    tz: tzinfo | None = ...,
) -> datetime: ...


@overload
def ago(
    __from: date,
    /,
    delta: timedelta = ...,
    *,
    days: int = ...,
    seconds: int = ...,
    microseconds: int = ...,
    minutes: int = ...,
    hours: int = ...,
    weeks: int = ...,
    months: int = ...,
    years: int = ...,
    tz: tzinfo | None = ...,
) -> date: ...


def ago(  # ruff: ignore[too-many-parameters]
    __from: datetime | date,
    /,
    delta: timedelta = Z,
    *,
    days: int = 0,
    seconds: int = 0,
    microseconds: int = 0,
    minutes: int = 0,
    hours: int = 0,
    weeks: int = 0,
    months: int = 0,
    years: int = 0,
    tz: tzinfo | None = None,
) -> datetime | date:
    """Return a date or datetime shifted backward by the given offsets.

    Returns:
        The shifted date or datetime.

    """
    relative_delta = relativedelta(
        days=days,
        seconds=seconds,
        microseconds=microseconds,
        minutes=minutes,
        hours=hours,
        weeks=weeks,
        months=months,
        years=years,
    )

    if isinstance(__from, datetime):
        return __from.astimezone(tz or __from.tzinfo) - delta - relative_delta

    if isinstance(__from, date):
        return (to_datetime(__from, tz) - delta - relative_delta).date()

    msg = f"Object of type {type(__from)} not supported!"
    raise NotImplementedError(msg)


@overload
def after(
    __from: datetime,
    /,
    delta: timedelta = ...,
    *,
    days: int = ...,
    seconds: int = ...,
    microseconds: int = ...,
    minutes: int = ...,
    hours: int = ...,
    weeks: int = ...,
    months: int = ...,
    years: int = ...,
    tz: tzinfo | None = ...,
) -> datetime: ...


@overload
def after(
    __from: date,
    /,
    delta: timedelta = ...,
    *,
    days: int = ...,
    seconds: int = ...,
    microseconds: int = ...,
    minutes: int = ...,
    hours: int = ...,
    weeks: int = ...,
    months: int = ...,
    years: int = ...,
    tz: tzinfo | None = ...,
) -> date: ...


def after(  # ruff: ignore[too-many-parameters]
    __from: datetime | date,
    /,
    delta: timedelta = Z,
    *,
    days: int = 0,
    seconds: int = 0,
    microseconds: int = 0,
    minutes: int = 0,
    hours: int = 0,
    weeks: int = 0,
    months: int = 0,
    years: int = 0,
    tz: tzinfo | None = None,
) -> datetime | date:
    """Return a date or datetime shifted forward by the given offsets.

    Returns:
        The shifted date or datetime.

    """
    relative_delta = relativedelta(
        days=days,
        seconds=seconds,
        microseconds=microseconds,
        minutes=minutes,
        hours=hours,
        weeks=weeks,
        months=months,
        years=years,
    )

    if isinstance(__from, datetime):
        return __from.astimezone(tz or __from.tzinfo) + delta + relative_delta

    if isinstance(__from, date):
        return (to_datetime(__from, tz) + delta + relative_delta).date()

    msg = f"Object of type {type(__from)} not supported!"
    raise NotImplementedError(msg)


@overload
def first(
    __for: datetime,
    /,
    *,
    period: Literal["MONTH", "YEAR"],
) -> datetime: ...


@overload
def first(__for: date, /, *, period: Literal["MONTH", "YEAR"]) -> date: ...


def first(
    __for: datetime | date,
    /,
    *,
    period: Literal["MONTH", "YEAR"],
) -> datetime | date:
    """Return the first moment of the month or year containing the input.

    Returns:
        The first date or datetime in the period.

    """
    tz = __for.tzinfo if isinstance(__for, datetime) else None
    if period == "MONTH":
        result = SAFE_AWARE_DATETIME_MIN.replace(
            __for.year,
            __for.month,
            tzinfo=tz,
        )
    elif period == "YEAR":
        result = SAFE_AWARE_DATETIME_MIN.replace(
            __for.year,
            tzinfo=tz,
        )
    else:
        msg = f"Period {period!r} is not supported!"
        raise NotImplementedError(msg)

    if not isinstance(__for, datetime):
        return result.date()

    return result


@overload
def last(
    __for: datetime,
    /,
    *,
    period: Literal["MONTH", "YEAR"],
) -> datetime: ...


@overload
def last(__for: date, /, *, period: Literal["MONTH", "YEAR"]) -> date: ...


def last(
    __for: datetime | date,
    /,
    *,
    period: Literal["MONTH", "YEAR"],
) -> datetime | date:
    """Return the last moment of the month or year containing the input.

    Returns:
        The last date or datetime in the period.

    """
    tz = __for.tzinfo if isinstance(__for, datetime) else None
    if period == "MONTH":
        _, number_of_days = calendar.monthrange(__for.year, __for.month)
        result = SAFE_AWARE_DATETIME_MAX.replace(
            __for.year,
            __for.month,
            number_of_days,
            tzinfo=tz,
        )
    elif period == "YEAR":
        result = SAFE_AWARE_DATETIME_MAX.replace(
            __for.year,
            tzinfo=tz,
        )
    else:
        msg = f"Period {period!r} is not supported!"
        raise NotImplementedError(msg)

    if not isinstance(__for, datetime):
        return result.date()

    return result


def to_tz(__datetime: datetime, /, *, tz: tzinfo = UTC) -> datetime:
    """Convert a datetime to the requested timezone, assigning it when naive.

    Returns:
        The converted timezone-aware datetime.

    """
    if __datetime.tzinfo is not None:
        return __datetime.astimezone(tz)
    return __datetime.replace(tzinfo=tz).astimezone(tz)
