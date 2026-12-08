from __future__ import annotations

from pydantic import Field
from typing_extensions import TypedDict

from ..core import RFC3339DateTime, SdkBaseModel


class SlotDateTimeRangeRequest(SdkBaseModel):
    earliest_time: RFC3339DateTime = Field(alias="EarliestTime")
    """The earliest date and time, in UTC, for the Scheduled Instance to start."""

    latest_time: RFC3339DateTime = Field(alias="LatestTime")
    """The latest date and time, in UTC, for the Scheduled Instance to start. This value must be later than or equal to
    the earliest date and at most three months in the future."""


class SlotDateTimeRangeRequestDict(TypedDict):
    earliest_time: RFC3339DateTime
    latest_time: RFC3339DateTime
