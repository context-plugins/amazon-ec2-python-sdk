from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .instance_capacity import InstanceCapacity, InstanceCapacityDict


class AvailableCapacity(SdkBaseModel):
    available_instance_capacity: Optional[list[InstanceCapacity]] = Field(
        default=UNSET, alias="AvailableInstanceCapacity"
    )
    """The number of instances that can be launched onto the Dedicated Host depending on the host's available capacity.
    For Dedicated Hosts that support multiple instance types, this parameter represents the number of instances for each
    instance size that is supported on the host."""

    available_v_cpus: Optional[int] = Field(default=UNSET, alias="AvailableVCpus")
    """The number of vCPUs available for launching instances onto the Dedicated Host."""


class AvailableCapacityDict(TypedDict):
    available_instance_capacity: NotRequired[list[InstanceCapacityDict]]
    available_v_cpus: NotRequired[int]
