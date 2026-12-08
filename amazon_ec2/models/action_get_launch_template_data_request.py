from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ActionGetLaunchTemplateDataRequest(SdkBaseModel):
    action: Literal["GetLaunchTemplateData"] = Field(default="GetLaunchTemplateData", alias="Action")
    version: Literal["2016-11-15"] = Field(default="2016-11-15", alias="Version")
    dry_run: Optional[bool] = Field(default=UNSET, alias="DryRun")
    """Checks whether you have the required permissions for the action, without actually making the request, and
    provides an error response. If you have the required permissions, the error response is DryRunOperation. Otherwise,
    it is UnauthorizedOperation."""

    instance_id: str = Field(alias="InstanceId")
    """The ID of the instance."""


class ActionGetLaunchTemplateDataRequestDict(TypedDict):
    action: Literal["GetLaunchTemplateData"]
    version: Literal["2016-11-15"]
    dry_run: NotRequired[bool]
    instance_id: str
