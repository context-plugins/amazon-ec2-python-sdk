from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .history_record import HistoryRecord, HistoryRecordDict


class DescribeSpotFleetRequestHistoryResponse(SdkBaseModel):
    history_records: Optional[list[HistoryRecord]] = Field(default=UNSET, alias="HistoryRecords")
    """Information about the events in the history of the Spot Fleet request."""

    last_evaluated_time: Optional[RFC3339DateTime] = Field(default=UNSET, alias="LastEvaluatedTime")
    """The last date and time for the events, in UTC format (for example, YYYY-MM-DDTHH:MM:SSZ). All records up to this
    time were retrieved. If nextToken indicates that there are more items, this value is not present."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """The token to include in another request to get the next page of items. This value is null when there are no more
    items to return."""

    spot_fleet_request_id: Optional[str] = Field(default=UNSET, alias="SpotFleetRequestId")
    """The ID of the Spot Fleet request."""

    start_time: Optional[RFC3339DateTime] = Field(default=UNSET, alias="StartTime")
    """The starting date and time for the events, in UTC format (for example, YYYY-MM-DDTHH:MM:SSZ)."""


class DescribeSpotFleetRequestHistoryResponseDict(TypedDict):
    history_records: NotRequired[list[HistoryRecordDict]]
    last_evaluated_time: NotRequired[RFC3339DateTime]
    next_token: NotRequired[str]
    spot_fleet_request_id: NotRequired[str]
    start_time: NotRequired[RFC3339DateTime]
