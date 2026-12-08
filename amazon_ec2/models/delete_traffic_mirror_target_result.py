from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class DeleteTrafficMirrorTargetResult(SdkBaseModel):
    traffic_mirror_target_id: Optional[str] = Field(default=UNSET, alias="TrafficMirrorTargetId")
    """The ID of the deleted Traffic Mirror target."""


class DeleteTrafficMirrorTargetResultDict(TypedDict):
    traffic_mirror_target_id: NotRequired[str]
