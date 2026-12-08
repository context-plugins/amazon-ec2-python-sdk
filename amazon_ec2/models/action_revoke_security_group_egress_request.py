from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .ip_permission import IpPermission, IpPermissionDict


class ActionRevokeSecurityGroupEgressRequest(SdkBaseModel):
    action: Literal["RevokeSecurityGroupEgress"] = Field(default="RevokeSecurityGroupEgress", alias="Action")
    version: Literal["2016-11-15"] = Field(default="2016-11-15", alias="Version")
    security_group_rule_ids: Optional[list[str]] = Field(default=UNSET, alias="SecurityGroupRuleIds")
    """The IDs of the security group rules."""

    dry_run: Optional[bool] = Field(default=UNSET, alias="DryRun")
    """Checks whether you have the required permissions for the action, without actually making the request, and
    provides an error response. If you have the required permissions, the error response is DryRunOperation. Otherwise,
    it is UnauthorizedOperation."""

    group_id: str = Field(alias="GroupId")
    """The ID of the security group."""

    source_security_group_name: Optional[str] = Field(default=UNSET, alias="SourceSecurityGroupName")
    """Not supported. Use a set of IP permissions to specify a destination security group."""

    source_security_group_owner_id: Optional[str] = Field(default=UNSET, alias="SourceSecurityGroupOwnerId")
    """Not supported. Use a set of IP permissions to specify a destination security group."""

    ip_protocol: Optional[str] = Field(default=UNSET, alias="IpProtocol")
    """Not supported. Use a set of IP permissions to specify the protocol name or number."""

    from_port: Optional[int] = Field(default=UNSET, alias="FromPort")
    """Not supported. Use a set of IP permissions to specify the port."""

    to_port: Optional[int] = Field(default=UNSET, alias="ToPort")
    """Not supported. Use a set of IP permissions to specify the port."""

    cidr_ip: Optional[str] = Field(default=UNSET, alias="CidrIp")
    """Not supported. Use a set of IP permissions to specify the CIDR."""

    ip_permissions: Optional[list[IpPermission]] = Field(default=UNSET, alias="IpPermissions")
    """The sets of IP permissions. You can't specify a destination security group and a CIDR IP address range in the
    same set of permissions."""


class ActionRevokeSecurityGroupEgressRequestDict(TypedDict):
    action: Literal["RevokeSecurityGroupEgress"]
    version: Literal["2016-11-15"]
    security_group_rule_ids: NotRequired[list[str]]
    dry_run: NotRequired[bool]
    group_id: str
    source_security_group_name: NotRequired[str]
    source_security_group_owner_id: NotRequired[str]
    ip_protocol: NotRequired[str]
    from_port: NotRequired[int]
    to_port: NotRequired[int]
    cidr_ip: NotRequired[str]
    ip_permissions: NotRequired[list[IpPermissionDict]]
