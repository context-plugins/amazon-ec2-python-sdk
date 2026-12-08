from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .traffic_mirror_target import TrafficMirrorTarget, TrafficMirrorTargetDict


class CreateTrafficMirrorTargetResult(SdkBaseModel):
    traffic_mirror_target: Optional[TrafficMirrorTarget] = Field(default=UNSET, alias="TrafficMirrorTarget")
    client_token: Optional[str] = Field(default=UNSET, alias="ClientToken")
    """Unique, case-sensitive identifier that you provide to ensure the idempotency of the request. For more
    information, see How to ensure idempotency."""


class CreateTrafficMirrorTargetResultDict(TypedDict):
    traffic_mirror_target: NotRequired[TrafficMirrorTargetDict]
    client_token: NotRequired[str]
