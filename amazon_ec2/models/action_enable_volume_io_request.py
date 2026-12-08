from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ActionEnableVolumeIoRequest(SdkBaseModel):
    action: Literal["EnableVolumeIO"] = Field(default="EnableVolumeIO", alias="Action")
    version: Literal["2016-11-15"] = Field(default="2016-11-15", alias="Version")
    dry_run: Optional[bool] = Field(default=UNSET, alias="DryRun")
    """Checks whether you have the required permissions for the action, without actually making the request, and
    provides an error response. If you have the required permissions, the error response is DryRunOperation. Otherwise,
    it is UnauthorizedOperation."""

    volume_id: str = Field(alias="VolumeId")
    """The ID of the volume."""


class ActionEnableVolumeIoRequestDict(TypedDict):
    action: Literal["EnableVolumeIO"]
    version: Literal["2016-11-15"]
    dry_run: NotRequired[bool]
    volume_id: str
