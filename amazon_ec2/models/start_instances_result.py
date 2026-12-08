from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .instance_state_change import InstanceStateChange, InstanceStateChangeDict


class StartInstancesResult(SdkBaseModel):
    starting_instances: Optional[list[InstanceStateChange]] = Field(default=UNSET, alias="StartingInstances")
    """Information about the started instances."""


class StartInstancesResultDict(TypedDict):
    starting_instances: NotRequired[list[InstanceStateChangeDict]]
