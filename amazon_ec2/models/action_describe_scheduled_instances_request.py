from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .filter import Filter, FilterDict
from .slot_start_time_range_request import SlotStartTimeRangeRequest, SlotStartTimeRangeRequestDict


class ActionDescribeScheduledInstancesRequest(SdkBaseModel):
    action: Literal["DescribeScheduledInstances"] = Field(default="DescribeScheduledInstances", alias="Action")
    version: Literal["2016-11-15"] = Field(default="2016-11-15", alias="Version")
    dry_run: Optional[bool] = Field(default=UNSET, alias="DryRun")
    """Checks whether you have the required permissions for the action, without actually making the request, and
    provides an error response. If you have the required permissions, the error response is DryRunOperation. Otherwise,
    it is UnauthorizedOperation."""

    filters: Optional[list[Filter]] = Field(default=UNSET, alias="Filters")
    """The filters. availability-zone - The Availability Zone (for example, us-west-2a). instance-type - The instance
    type (for example, c4.large). platform - The platform (Linux/UNIX or Windows)."""

    max_results: Optional[int] = Field(default=UNSET, alias="MaxResults")
    """The maximum number of results to return in a single call. This value can be between 5 and 300. The default value
    is 100. To retrieve the remaining results, make another call with the returned NextToken value."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """The token for the next set of results."""

    scheduled_instance_ids: Optional[list[str]] = Field(default=UNSET, alias="ScheduledInstanceIds")
    """The Scheduled Instance IDs."""

    slot_start_time_range: Optional[SlotStartTimeRangeRequest] = Field(default=UNSET, alias="SlotStartTimeRange")


class ActionDescribeScheduledInstancesRequestDict(TypedDict):
    action: Literal["DescribeScheduledInstances"]
    version: Literal["2016-11-15"]
    dry_run: NotRequired[bool]
    filters: NotRequired[list[FilterDict]]
    max_results: NotRequired[int]
    next_token: NotRequired[str]
    scheduled_instance_ids: NotRequired[list[str]]
    slot_start_time_range: NotRequired[SlotStartTimeRangeRequestDict]
