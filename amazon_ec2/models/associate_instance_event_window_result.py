from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .instance_event_window import InstanceEventWindow, InstanceEventWindowDict


class AssociateInstanceEventWindowResult(SdkBaseModel):
    instance_event_window: Optional[InstanceEventWindow] = Field(default=UNSET, alias="InstanceEventWindow")


class AssociateInstanceEventWindowResultDict(TypedDict):
    instance_event_window: NotRequired[InstanceEventWindowDict]
