from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .ip_permission import IpPermission, IpPermissionDict


class ActionRevokeSecurityGroupIngressRequest(SdkBaseModel):
    action: Literal["RevokeSecurityGroupIngress"] = Field(default="RevokeSecurityGroupIngress", alias="Action")
    version: Literal["2016-11-15"] = Field(default="2016-11-15", alias="Version")
    cidr_ip: Optional[str] = Field(default=UNSET, alias="CidrIp")
    """The CIDR IP address range. You can't specify this parameter when specifying a source security group."""

    from_port: Optional[int] = Field(default=UNSET, alias="FromPort")
    """If the protocol is TCP or UDP, this is the start of the port range. If the protocol is ICMP, this is the ICMP
    type or -1 (all ICMP types)."""

    group_id: Optional[str] = Field(default=UNSET, alias="GroupId")
    """The ID of the security group."""

    group_name: Optional[str] = Field(default=UNSET, alias="GroupName")
    """[Default VPC] The name of the security group. You must specify either the security group ID or the security group
    name in the request. For security groups in a nondefault VPC, you must specify the security group ID."""

    ip_permissions: Optional[list[IpPermission]] = Field(default=UNSET, alias="IpPermissions")
    """The sets of IP permissions. You can't specify a source security group and a CIDR IP address range in the same set
    of permissions."""

    ip_protocol: Optional[str] = Field(default=UNSET, alias="IpProtocol")
    """The IP protocol name (tcp, udp, icmp) or number (see Protocol Numbers). Use -1 to specify all."""

    source_security_group_name: Optional[str] = Field(default=UNSET, alias="SourceSecurityGroupName")
    """[Default VPC] The name of the source security group. You can't specify this parameter in combination with the
    following parameters: the CIDR IP address range, the start of the port range, the IP protocol, and the end of the
    port range. The source security group must be in the same VPC. To revoke a specific rule for an IP protocol and port
    range, use a set of IP permissions instead."""

    source_security_group_owner_id: Optional[str] = Field(default=UNSET, alias="SourceSecurityGroupOwnerId")
    """Not supported."""

    to_port: Optional[int] = Field(default=UNSET, alias="ToPort")
    """If the protocol is TCP or UDP, this is the end of the port range. If the protocol is ICMP, this is the ICMP code
    or -1 (all ICMP codes)."""

    security_group_rule_ids: Optional[list[str]] = Field(default=UNSET, alias="SecurityGroupRuleIds")
    """The IDs of the security group rules."""

    dry_run: Optional[bool] = Field(default=UNSET, alias="DryRun")
    """Checks whether you have the required permissions for the action, without actually making the request, and
    provides an error response. If you have the required permissions, the error response is DryRunOperation. Otherwise,
    it is UnauthorizedOperation."""


class ActionRevokeSecurityGroupIngressRequestDict(TypedDict):
    action: Literal["RevokeSecurityGroupIngress"]
    version: Literal["2016-11-15"]
    cidr_ip: NotRequired[str]
    from_port: NotRequired[int]
    group_id: NotRequired[str]
    group_name: NotRequired[str]
    ip_permissions: NotRequired[list[IpPermissionDict]]
    ip_protocol: NotRequired[str]
    source_security_group_name: NotRequired[str]
    source_security_group_owner_id: NotRequired[str]
    to_port: NotRequired[int]
    security_group_rule_ids: NotRequired[list[str]]
    dry_run: NotRequired[bool]
