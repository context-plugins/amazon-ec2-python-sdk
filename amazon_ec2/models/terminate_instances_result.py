from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .instance_state_change import InstanceStateChange, InstanceStateChangeDict


class TerminateInstancesResult(SdkBaseModel):
    terminating_instances: Optional[list[InstanceStateChange]] = Field(default=UNSET, alias="TerminatingInstances")
    """Information about the terminated instances."""


class TerminateInstancesResultDict(TypedDict):
    terminating_instances: NotRequired[list[InstanceStateChangeDict]]
