from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.end_week_day import EndWeekDayOrStr
from .enums.start_week_day import StartWeekDayOrStr


class InstanceEventWindowTimeRangeRequest(SdkBaseModel):
    start_week_day: Optional[StartWeekDayOrStr] = Field(default=UNSET, alias="StartWeekDay")
    """The day on which the time range begins."""

    start_hour: Optional[int] = Field(default=UNSET, alias="StartHour")
    """The hour when the time range begins."""

    end_week_day: Optional[EndWeekDayOrStr] = Field(default=UNSET, alias="EndWeekDay")
    """The day on which the time range ends."""

    end_hour: Optional[int] = Field(default=UNSET, alias="EndHour")
    """The hour when the time range ends."""


class InstanceEventWindowTimeRangeRequestDict(TypedDict):
    start_week_day: NotRequired[StartWeekDayOrStr]
    start_hour: NotRequired[int]
    end_week_day: NotRequired[EndWeekDayOrStr]
    end_hour: NotRequired[int]
