from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .traffic_mirror_session import TrafficMirrorSession, TrafficMirrorSessionDict


class CreateTrafficMirrorSessionResult(SdkBaseModel):
    traffic_mirror_session: Optional[TrafficMirrorSession] = Field(default=UNSET, alias="TrafficMirrorSession")
    client_token: Optional[str] = Field(default=UNSET, alias="ClientToken")
    """Unique, case-sensitive identifier that you provide to ensure the idempotency of the request. For more
    information, see How to ensure idempotency."""


class CreateTrafficMirrorSessionResultDict(TypedDict):
    traffic_mirror_session: NotRequired[TrafficMirrorSessionDict]
    client_token: NotRequired[str]
