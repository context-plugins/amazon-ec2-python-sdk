from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class InstanceCapacity(SdkBaseModel):
    available_capacity: Optional[int] = Field(default=UNSET, alias="AvailableCapacity")
    """The number of instances that can be launched onto the Dedicated Host based on the host's available capacity."""

    instance_type: Optional[str] = Field(default=UNSET, alias="InstanceType")
    """The instance type supported by the Dedicated Host."""

    total_capacity: Optional[int] = Field(default=UNSET, alias="TotalCapacity")
    """The total number of instances that can be launched onto the Dedicated Host if there are no instances running on
    it."""


class InstanceCapacityDict(TypedDict):
    available_capacity: NotRequired[int]
    instance_type: NotRequired[str]
    total_capacity: NotRequired[int]
