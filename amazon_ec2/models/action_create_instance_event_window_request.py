from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .instance_event_window_time_range_request import (
    InstanceEventWindowTimeRangeRequest,
    InstanceEventWindowTimeRangeRequestDict,
)
from .tag_specification import TagSpecification, TagSpecificationDict


class ActionCreateInstanceEventWindowRequest(SdkBaseModel):
    action: Literal["CreateInstanceEventWindow"] = Field(default="CreateInstanceEventWindow", alias="Action")
    version: Literal["2016-11-15"] = Field(default="2016-11-15", alias="Version")
    dry_run: Optional[bool] = Field(default=UNSET, alias="DryRun")
    """Checks whether you have the required permissions for the action, without actually making the request, and
    provides an error response. If you have the required permissions, the error response is DryRunOperation. Otherwise,
    it is UnauthorizedOperation."""

    name: Optional[str] = Field(default=UNSET, alias="Name")
    """The name of the event window."""

    time_ranges: Optional[list[InstanceEventWindowTimeRangeRequest]] = Field(default=UNSET, alias="TimeRanges")
    """The time range for the event window. If you specify a time range, you can't specify a cron expression."""

    cron_expression: Optional[str] = Field(default=UNSET, alias="CronExpression")
    """The cron expression for the event window, for example, * 0-4,20-23 * * 1,5. If you specify a cron expression, you
    can't specify a time range. Constraints: Only hour and day of the week values are supported. For day of the week
    values, you can specify either integers 0 through 6, or alternative single values SUN through SAT. The minute,
    month, and year must be specified by *. The hour value must be one or a multiple range, for example, 0-4 or
    0-4,20-23. Each hour range must be >= 2 hours, for example, 0-2 or 20-23. The event window must be >= 4 hours. The
    combined total time ranges in the event"""

    tag_specifications: Optional[list[TagSpecification]] = Field(default=UNSET, alias="TagSpecifications")
    """The tags to apply to the event window."""


class ActionCreateInstanceEventWindowRequestDict(TypedDict):
    action: Literal["CreateInstanceEventWindow"]
    version: Literal["2016-11-15"]
    dry_run: NotRequired[bool]
    name: NotRequired[str]
    time_ranges: NotRequired[list[InstanceEventWindowTimeRangeRequestDict]]
    cron_expression: NotRequired[str]
    tag_specifications: NotRequired[list[TagSpecificationDict]]
