from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .traffic_mirror_filter import TrafficMirrorFilter, TrafficMirrorFilterDict


class CreateTrafficMirrorFilterResult(SdkBaseModel):
    traffic_mirror_filter: Optional[TrafficMirrorFilter] = Field(default=UNSET, alias="TrafficMirrorFilter")
    client_token: Optional[str] = Field(default=UNSET, alias="ClientToken")
    """Unique, case-sensitive identifier that you provide to ensure the idempotency of the request. For more
    information, see How to ensure idempotency."""


class CreateTrafficMirrorFilterResultDict(TypedDict):
    traffic_mirror_filter: NotRequired[TrafficMirrorFilterDict]
    client_token: NotRequired[str]
