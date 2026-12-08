from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ActionAttachClassicLinkVpcRequest(SdkBaseModel):
    action: Literal["AttachClassicLinkVpc"] = Field(default="AttachClassicLinkVpc", alias="Action")
    version: Literal["2016-11-15"] = Field(default="2016-11-15", alias="Version")
    dry_run: Optional[bool] = Field(default=UNSET, alias="DryRun")
    """Checks whether you have the required permissions for the action, without actually making the request, and
    provides an error response. If you have the required permissions, the error response is DryRunOperation. Otherwise,
    it is UnauthorizedOperation."""

    instance_id: str = Field(alias="InstanceId")
    """The ID of the EC2-Classic instance."""

    vpc_id: str = Field(alias="VpcId")
    """The ID of the ClassicLink-enabled VPC."""

    groups: list[str] = Field(alias="Groups")
    """The IDs of the security groups. You cannot specify security groups from a different VPC."""


class ActionAttachClassicLinkVpcRequestDict(TypedDict):
    action: Literal["AttachClassicLinkVpc"]
    version: Literal["2016-11-15"]
    dry_run: NotRequired[bool]
    instance_id: str
    vpc_id: str
    groups: list[str]
