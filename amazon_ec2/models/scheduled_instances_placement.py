from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ScheduledInstancesPlacement(SdkBaseModel):
    availability_zone: Optional[str] = Field(default=UNSET, alias="AvailabilityZone")
    """The Availability Zone."""

    group_name: Optional[str] = Field(default=UNSET, alias="GroupName")
    """The name of the placement group."""


class ScheduledInstancesPlacementDict(TypedDict):
    availability_zone: NotRequired[str]
    group_name: NotRequired[str]
