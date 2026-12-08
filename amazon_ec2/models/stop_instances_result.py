from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .instance_state_change import InstanceStateChange, InstanceStateChangeDict


class StopInstancesResult(SdkBaseModel):
    stopping_instances: Optional[list[InstanceStateChange]] = Field(default=UNSET, alias="StoppingInstances")
    """Information about the stopped instances."""


class StopInstancesResultDict(TypedDict):
    stopping_instances: NotRequired[list[InstanceStateChangeDict]]
