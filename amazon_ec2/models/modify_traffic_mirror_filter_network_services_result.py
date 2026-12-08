from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .traffic_mirror_filter import TrafficMirrorFilter, TrafficMirrorFilterDict


class ModifyTrafficMirrorFilterNetworkServicesResult(SdkBaseModel):
    traffic_mirror_filter: Optional[TrafficMirrorFilter] = Field(default=UNSET, alias="TrafficMirrorFilter")


class ModifyTrafficMirrorFilterNetworkServicesResultDict(TypedDict):
    traffic_mirror_filter: NotRequired[TrafficMirrorFilterDict]
