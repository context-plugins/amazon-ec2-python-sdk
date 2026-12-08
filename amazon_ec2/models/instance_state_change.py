from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .instance_state import InstanceState, InstanceStateDict


class InstanceStateChange(SdkBaseModel):
    instance_id: Optional[str] = Field(default=UNSET, alias="InstanceId")
    """The ID of the instance."""

    current_state: Optional[InstanceState] = Field(default=UNSET, alias="CurrentState")
    previous_state: Optional[InstanceState] = Field(default=UNSET, alias="PreviousState")


class InstanceStateChangeDict(TypedDict):
    instance_id: NotRequired[str]
    current_state: NotRequired[InstanceStateDict]
    previous_state: NotRequired[InstanceStateDict]
