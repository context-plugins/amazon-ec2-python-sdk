from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ActionResetImageAttributeRequest(SdkBaseModel):
    action: Literal["ResetImageAttribute"] = Field(default="ResetImageAttribute", alias="Action")
    version: Literal["2016-11-15"] = Field(default="2016-11-15", alias="Version")
    attribute: Literal["launchPermission"] = Field(default="launchPermission", alias="Attribute")
    """The attribute to reset (currently you can only reset the launch permission attribute)."""

    image_id: str = Field(alias="ImageId")
    """The ID of the AMI."""

    dry_run: Optional[bool] = Field(default=UNSET, alias="DryRun")
    """Checks whether you have the required permissions for the action, without actually making the request, and
    provides an error response. If you have the required permissions, the error response is DryRunOperation. Otherwise,
    it is UnauthorizedOperation."""


class ActionResetImageAttributeRequestDict(TypedDict):
    action: Literal["ResetImageAttribute"]
    version: Literal["2016-11-15"]
    attribute: Literal["launchPermission"]
    image_id: str
    dry_run: NotRequired[bool]
