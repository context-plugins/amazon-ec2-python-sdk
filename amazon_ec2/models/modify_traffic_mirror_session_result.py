from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .traffic_mirror_session import TrafficMirrorSession, TrafficMirrorSessionDict


class ModifyTrafficMirrorSessionResult(SdkBaseModel):
    traffic_mirror_session: Optional[TrafficMirrorSession] = Field(default=UNSET, alias="TrafficMirrorSession")


class ModifyTrafficMirrorSessionResultDict(TypedDict):
    traffic_mirror_session: NotRequired[TrafficMirrorSessionDict]
