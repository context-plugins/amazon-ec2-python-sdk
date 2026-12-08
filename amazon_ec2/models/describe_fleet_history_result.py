from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .history_record_entry import HistoryRecordEntry, HistoryRecordEntryDict


class DescribeFleetHistoryResult(SdkBaseModel):
    history_records: Optional[list[HistoryRecordEntry]] = Field(default=UNSET, alias="HistoryRecords")
    """Information about the events in the history of the EC2 Fleet."""

    last_evaluated_time: Optional[RFC3339DateTime] = Field(default=UNSET, alias="LastEvaluatedTime")
    """The last date and time for the events, in UTC format (for example, YYYY-MM-DDTHH:MM:SSZ). All records up to this
    time were retrieved. If nextToken indicates that there are more items, this value is not present."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """The token to include in another request to get the next page of items. This value is null when there are no more
    items to return."""

    fleet_id: Optional[str] = Field(default=UNSET, alias="FleetId")
    """The ID of the EC Fleet."""

    start_time: Optional[RFC3339DateTime] = Field(default=UNSET, alias="StartTime")
    """The start date and time for the events, in UTC format (for example, YYYY-MM-DDTHH:MM:SSZ)."""


class DescribeFleetHistoryResultDict(TypedDict):
    history_records: NotRequired[list[HistoryRecordEntryDict]]
    last_evaluated_time: NotRequired[RFC3339DateTime]
    next_token: NotRequired[str]
    fleet_id: NotRequired[str]
    start_time: NotRequired[RFC3339DateTime]
