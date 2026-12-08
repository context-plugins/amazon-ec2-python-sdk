from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ScheduledInstanceRecurrenceRequest(SdkBaseModel):
    frequency: Optional[str] = Field(default=UNSET, alias="Frequency")
    """The frequency (Daily, Weekly, or Monthly)."""

    interval: Optional[int] = Field(default=UNSET, alias="Interval")
    """The interval quantity. The interval unit depends on the value of Frequency. For example, every 2 weeks or every 2
    months."""

    occurrence_days: Optional[list[int]] = Field(default=UNSET, alias="OccurrenceDays")
    """The days. For a monthly schedule, this is one or more days of the month (1-31). For a weekly schedule, this is
    one or more days of the week (1-7, where 1 is Sunday). You can't specify this value with a daily schedule. If the
    occurrence is relative to the end of the month, you can specify only a single day."""

    occurrence_relative_to_end: Optional[bool] = Field(default=UNSET, alias="OccurrenceRelativeToEnd")
    """Indicates whether the occurrence is relative to the end of the specified week or month. You can't specify this
    value with a daily schedule."""

    occurrence_unit: Optional[str] = Field(default=UNSET, alias="OccurrenceUnit")
    """The unit for OccurrenceDays (DayOfWeek or DayOfMonth). This value is required for a monthly schedule. You can't
    specify DayOfWeek with a weekly schedule. You can't specify this value with a daily schedule."""


class ScheduledInstanceRecurrenceRequestDict(TypedDict):
    frequency: NotRequired[str]
    interval: NotRequired[int]
    occurrence_days: NotRequired[list[int]]
    occurrence_relative_to_end: NotRequired[bool]
    occurrence_unit: NotRequired[str]
