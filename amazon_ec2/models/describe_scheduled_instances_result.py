from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .scheduled_instance import ScheduledInstance, ScheduledInstanceDict


class DescribeScheduledInstancesResult(SdkBaseModel):
    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """The token required to retrieve the next set of results. This value is null when there are no more results to
    return."""

    scheduled_instance_set: Optional[list[ScheduledInstance]] = Field(default=UNSET, alias="ScheduledInstanceSet")
    """Information about the Scheduled Instances."""


class DescribeScheduledInstancesResultDict(TypedDict):
    next_token: NotRequired[str]
    scheduled_instance_set: NotRequired[list[ScheduledInstanceDict]]
