from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ActionDisableVpcClassicLinkRequest(SdkBaseModel):
    action: Literal["DisableVpcClassicLink"] = Field(default="DisableVpcClassicLink", alias="Action")
    version: Literal["2016-11-15"] = Field(default="2016-11-15", alias="Version")
    dry_run: Optional[bool] = Field(default=UNSET, alias="DryRun")
    """Checks whether you have the required permissions for the action, without actually making the request, and
    provides an error response. If you have the required permissions, the error response is DryRunOperation. Otherwise,
    it is UnauthorizedOperation."""

    vpc_id: str = Field(alias="VpcId")
    """The ID of the VPC."""


class ActionDisableVpcClassicLinkRequestDict(TypedDict):
    action: Literal["DisableVpcClassicLink"]
    version: Literal["2016-11-15"]
    dry_run: NotRequired[bool]
    vpc_id: str
