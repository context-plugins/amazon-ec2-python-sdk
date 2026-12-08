from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class DeleteTrafficMirrorFilterResult(SdkBaseModel):
    traffic_mirror_filter_id: Optional[str] = Field(default=UNSET, alias="TrafficMirrorFilterId")
    """The ID of the Traffic Mirror filter."""


class DeleteTrafficMirrorFilterResultDict(TypedDict):
    traffic_mirror_filter_id: NotRequired[str]
