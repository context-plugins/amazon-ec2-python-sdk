from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ActionDisassociateSecurityGroupVpcRequest(SdkBaseModel):
    action: Literal["DisassociateSecurityGroupVpc"] = Field(default="DisassociateSecurityGroupVpc", alias="Action")
    version: Literal["2016-11-15"] = Field(default="2016-11-15", alias="Version")
    group_id: str = Field(alias="GroupId")
    """A security group ID."""

    vpc_id: str = Field(alias="VpcId")
    """A VPC ID."""

    dry_run: Optional[bool] = Field(default=UNSET, alias="DryRun")
    """Checks whether you have the required permissions for the action, without actually making the request, and
    provides an error response. If you have the required permissions, the error response is DryRunOperation. Otherwise,
    it is UnauthorizedOperation."""


class ActionDisassociateSecurityGroupVpcRequestDict(TypedDict):
    action: Literal["DisassociateSecurityGroupVpc"]
    version: Literal["2016-11-15"]
    group_id: str
    vpc_id: str
    dry_run: NotRequired[bool]
