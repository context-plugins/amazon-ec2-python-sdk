from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ActionDeleteTrafficMirrorFilterRequest(SdkBaseModel):
    action: Literal["DeleteTrafficMirrorFilter"] = Field(default="DeleteTrafficMirrorFilter", alias="Action")
    version: Literal["2016-11-15"] = Field(default="2016-11-15", alias="Version")
    traffic_mirror_filter_id: str = Field(alias="TrafficMirrorFilterId")
    """The ID of the Traffic Mirror filter."""

    dry_run: Optional[bool] = Field(default=UNSET, alias="DryRun")
    """Checks whether you have the required permissions for the action, without actually making the request, and
    provides an error response. If you have the required permissions, the error response is DryRunOperation. Otherwise,
    it is UnauthorizedOperation."""


class ActionDeleteTrafficMirrorFilterRequestDict(TypedDict):
    action: Literal["DeleteTrafficMirrorFilter"]
    version: Literal["2016-11-15"]
    traffic_mirror_filter_id: str
    dry_run: NotRequired[bool]
