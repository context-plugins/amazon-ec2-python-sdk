from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .instance_event_window_state_change import InstanceEventWindowStateChange, InstanceEventWindowStateChangeDict


class DeleteInstanceEventWindowResult(SdkBaseModel):
    instance_event_window_state: Optional[InstanceEventWindowStateChange] = Field(
        default=UNSET, alias="InstanceEventWindowState"
    )


class DeleteInstanceEventWindowResultDict(TypedDict):
    instance_event_window_state: NotRequired[InstanceEventWindowStateChangeDict]
