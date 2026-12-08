from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ActionDeleteSecurityGroupRequest(SdkBaseModel):
    action: Literal["DeleteSecurityGroup"] = Field(default="DeleteSecurityGroup", alias="Action")
    version: Literal["2016-11-15"] = Field(default="2016-11-15", alias="Version")
    group_id: Optional[str] = Field(default=UNSET, alias="GroupId")
    """The ID of the security group."""

    group_name: Optional[str] = Field(default=UNSET, alias="GroupName")
    """[Default VPC] The name of the security group. You can specify either the security group name or the security
    group ID. For security groups in a nondefault VPC, you must specify the security group ID."""

    dry_run: Optional[bool] = Field(default=UNSET, alias="DryRun")
    """Checks whether you have the required permissions for the action, without actually making the request, and
    provides an error response. If you have the required permissions, the error response is DryRunOperation. Otherwise,
    it is UnauthorizedOperation."""


class ActionDeleteSecurityGroupRequestDict(TypedDict):
    action: Literal["DeleteSecurityGroup"]
    version: Literal["2016-11-15"]
    group_id: NotRequired[str]
    group_name: NotRequired[str]
    dry_run: NotRequired[bool]
