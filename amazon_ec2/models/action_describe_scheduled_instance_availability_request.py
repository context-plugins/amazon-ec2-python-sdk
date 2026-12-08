from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .filter import Filter, FilterDict
from .scheduled_instance_recurrence_request import (
    ScheduledInstanceRecurrenceRequest,
    ScheduledInstanceRecurrenceRequestDict,
)
from .slot_date_time_range_request import SlotDateTimeRangeRequest, SlotDateTimeRangeRequestDict


class ActionDescribeScheduledInstanceAvailabilityRequest(SdkBaseModel):
    action: Literal["DescribeScheduledInstanceAvailability"] = Field(
        default="DescribeScheduledInstanceAvailability", alias="Action"
    )
    version: Literal["2016-11-15"] = Field(default="2016-11-15", alias="Version")
    dry_run: Optional[bool] = Field(default=UNSET, alias="DryRun")
    """Checks whether you have the required permissions for the action, without actually making the request, and
    provides an error response. If you have the required permissions, the error response is DryRunOperation. Otherwise,
    it is UnauthorizedOperation."""

    filters: Optional[list[Filter]] = Field(default=UNSET, alias="Filters")
    """The filters. availability-zone - The Availability Zone (for example, us-west-2a). instance-type - The instance
    type (for example, c4.large). platform - The platform (Linux/UNIX or Windows)."""

    first_slot_start_time_range: SlotDateTimeRangeRequest = Field(alias="FirstSlotStartTimeRange")
    max_results: Optional[int] = Field(default=UNSET, alias="MaxResults")
    """The maximum number of results to return in a single call. This value can be between 5 and 300. The default value
    is 300. To retrieve the remaining results, make another call with the returned NextToken value."""

    max_slot_duration_in_hours: Optional[int] = Field(default=UNSET, alias="MaxSlotDurationInHours")
    """The maximum available duration, in hours. This value must be greater than MinSlotDurationInHours and less than
    1,720."""

    min_slot_duration_in_hours: Optional[int] = Field(default=UNSET, alias="MinSlotDurationInHours")
    """The minimum available duration, in hours. The minimum required duration is 1,200 hours per year. For example, the
    minimum daily schedule is 4 hours, the minimum weekly schedule is 24 hours, and the minimum monthly schedule is 100
    hours."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """The token for the next set of results."""

    recurrence: ScheduledInstanceRecurrenceRequest = Field(alias="Recurrence")


class ActionDescribeScheduledInstanceAvailabilityRequestDict(TypedDict):
    action: Literal["DescribeScheduledInstanceAvailability"]
    version: Literal["2016-11-15"]
    dry_run: NotRequired[bool]
    filters: NotRequired[list[FilterDict]]
    first_slot_start_time_range: SlotDateTimeRangeRequestDict
    max_results: NotRequired[int]
    max_slot_duration_in_hours: NotRequired[int]
    min_slot_duration_in_hours: NotRequired[int]
    next_token: NotRequired[str]
    recurrence: ScheduledInstanceRecurrenceRequestDict
