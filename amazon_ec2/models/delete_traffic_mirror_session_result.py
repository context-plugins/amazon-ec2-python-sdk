from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class DeleteTrafficMirrorSessionResult(SdkBaseModel):
    traffic_mirror_session_id: Optional[str] = Field(default=UNSET, alias="TrafficMirrorSessionId")
    """The ID of the deleted Traffic Mirror session."""


class DeleteTrafficMirrorSessionResultDict(TypedDict):
    traffic_mirror_session_id: NotRequired[str]
