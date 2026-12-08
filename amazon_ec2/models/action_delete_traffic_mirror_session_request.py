from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ActionDeleteTrafficMirrorSessionRequest(SdkBaseModel):
    action: Literal["DeleteTrafficMirrorSession"] = Field(default="DeleteTrafficMirrorSession", alias="Action")
    version: Literal["2016-11-15"] = Field(default="2016-11-15", alias="Version")
    traffic_mirror_session_id: str = Field(alias="TrafficMirrorSessionId")
    """The ID of the Traffic Mirror session."""

    dry_run: Optional[bool] = Field(default=UNSET, alias="DryRun")
    """Checks whether you have the required permissions for the action, without actually making the request, and
    provides an error response. If you have the required permissions, the error response is DryRunOperation. Otherwise,
    it is UnauthorizedOperation."""


class ActionDeleteTrafficMirrorSessionRequestDict(TypedDict):
    action: Literal["DeleteTrafficMirrorSession"]
    version: Literal["2016-11-15"]
    traffic_mirror_session_id: str
    dry_run: NotRequired[bool]
