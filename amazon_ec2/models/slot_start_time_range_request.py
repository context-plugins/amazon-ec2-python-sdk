from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel


class SlotStartTimeRangeRequest(SdkBaseModel):
    earliest_time: Optional[RFC3339DateTime] = Field(default=UNSET, alias="EarliestTime")
    """The earliest date and time, in UTC, for the Scheduled Instance to start."""

    latest_time: Optional[RFC3339DateTime] = Field(default=UNSET, alias="LatestTime")
    """The latest date and time, in UTC, for the Scheduled Instance to start."""


class SlotStartTimeRangeRequestDict(TypedDict):
    earliest_time: NotRequired[RFC3339DateTime]
    latest_time: NotRequired[RFC3339DateTime]
