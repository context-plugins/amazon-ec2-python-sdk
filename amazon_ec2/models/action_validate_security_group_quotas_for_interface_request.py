from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ActionValidateSecurityGroupQuotasForInterfaceRequest(SdkBaseModel):
    action: Literal["ValidateSecurityGroupQuotasForInterface"] = Field(
        default="ValidateSecurityGroupQuotasForInterface", alias="Action"
    )
    version: Literal["2016-11-15"] = Field(default="2016-11-15", alias="Version")
    security_group_ids: list[str] = Field(alias="SecurityGroupIds")
    """The IDs of the security groups to validate for association with a single network interface. You must specify at
    least one ID, and each ID must be unique. The number of IDs cannot exceed the maximum number of security groups
    allowed per network interface."""

    dry_run: Optional[bool] = Field(default=UNSET, alias="DryRun")
    """Checks whether you have the required permissions for the action, without actually making the request, and
    provides an error response. If you have the required permissions, the error response is DryRunOperation. Otherwise,
    it is UnauthorizedOperation."""


class ActionValidateSecurityGroupQuotasForInterfaceRequestDict(TypedDict):
    action: Literal["ValidateSecurityGroupQuotasForInterface"]
    version: Literal["2016-11-15"]
    security_group_ids: list[str]
    dry_run: NotRequired[bool]
