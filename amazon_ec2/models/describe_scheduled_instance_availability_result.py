from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .scheduled_instance_availability import ScheduledInstanceAvailability, ScheduledInstanceAvailabilityDict


class DescribeScheduledInstanceAvailabilityResult(SdkBaseModel):
    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """The token required to retrieve the next set of results. This value is null when there are no more results to
    return."""

    scheduled_instance_availability_set: Optional[list[ScheduledInstanceAvailability]] = Field(
        default=UNSET, alias="ScheduledInstanceAvailabilitySet"
    )
    """Information about the available Scheduled Instances."""


class DescribeScheduledInstanceAvailabilityResultDict(TypedDict):
    next_token: NotRequired[str]
    scheduled_instance_availability_set: NotRequired[list[ScheduledInstanceAvailabilityDict]]
