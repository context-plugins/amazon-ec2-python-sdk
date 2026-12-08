from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .ip_permission import IpPermission, IpPermissionDict
from .tag_specification import TagSpecification, TagSpecificationDict


class ActionAuthorizeSecurityGroupIngressRequest(SdkBaseModel):
    action: Literal["AuthorizeSecurityGroupIngress"] = Field(default="AuthorizeSecurityGroupIngress", alias="Action")
    version: Literal["2016-11-15"] = Field(default="2016-11-15", alias="Version")
    cidr_ip: Optional[str] = Field(default=UNSET, alias="CidrIp")
    """The IPv4 address range, in CIDR format. Amazon Web Services canonicalizes IPv4 and IPv6 CIDRs. For example, if
    you specify 100.68.0.18/18 for the CIDR block, Amazon Web Services canonicalizes the CIDR block to 100.68.0.0/18.
    Any subsequent DescribeSecurityGroups and DescribeSecurityGroupRules calls will return the canonicalized form of the
    CIDR block. Additionally, if you attempt to add another rule with the non-canonical form of the CIDR (such as
    100.68.0.18/18) and there is already a rule for the canonicalized form of the CIDR block (such as 100.68.0.0/18),
    the API throws an duplicate rule e"""

    from_port: Optional[int] = Field(default=UNSET, alias="FromPort")
    """If the protocol is TCP or UDP, this is the start of the port range. If the protocol is ICMP, this is the ICMP
    type or -1 (all ICMP types). To specify multiple rules and descriptions for the rules, use IP permissions
    instead."""

    group_id: Optional[str] = Field(default=UNSET, alias="GroupId")
    """The ID of the security group."""

    group_name: Optional[str] = Field(default=UNSET, alias="GroupName")
    """[Default VPC] The name of the security group. For security groups for a default VPC you can specify either the ID
    or the name of the security group. For security groups for a nondefault VPC, you must specify the ID of the security
    group."""

    ip_permissions: Optional[list[IpPermission]] = Field(default=UNSET, alias="IpPermissions")
    """The permissions for the security group rules."""

    ip_protocol: Optional[str] = Field(default=UNSET, alias="IpProtocol")
    """The IP protocol name (tcp, udp, icmp) or number (see Protocol Numbers). To specify all protocols, use -1. To
    specify icmpv6, use IP permissions instead. If you specify a protocol other than one of the supported values,
    traffic is allowed on all ports, regardless of any ports that you specify. To specify multiple rules and
    descriptions for the rules, use IP permissions instead."""

    source_security_group_name: Optional[str] = Field(default=UNSET, alias="SourceSecurityGroupName")
    """[Default VPC] The name of the source security group. The rule grants full ICMP, UDP, and TCP access. To create a
    rule with a specific protocol and port range, specify a set of IP permissions instead."""

    source_security_group_owner_id: Optional[str] = Field(default=UNSET, alias="SourceSecurityGroupOwnerId")
    """The Amazon Web Services account ID for the source security group, if the source security group is in a different
    account. The rule grants full ICMP, UDP, and TCP access. To create a rule with a specific protocol and port range,
    use IP permissions instead."""

    to_port: Optional[int] = Field(default=UNSET, alias="ToPort")
    """If the protocol is TCP or UDP, this is the end of the port range. If the protocol is ICMP, this is the ICMP code
    or -1 (all ICMP codes). If the start port is -1 (all ICMP types), then the end port must be -1 (all ICMP codes). To
    specify multiple rules and descriptions for the rules, use IP permissions instead."""

    tag_specifications: Optional[list[TagSpecification]] = Field(default=UNSET, alias="TagSpecifications")
    """The tags applied to the security group rule."""

    dry_run: Optional[bool] = Field(default=UNSET, alias="DryRun")
    """Checks whether you have the required permissions for the action, without actually making the request, and
    provides an error response. If you have the required permissions, the error response is DryRunOperation. Otherwise,
    it is UnauthorizedOperation."""


class ActionAuthorizeSecurityGroupIngressRequestDict(TypedDict):
    action: Literal["AuthorizeSecurityGroupIngress"]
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
    tag_specifications: NotRequired[list[TagSpecificationDict]]
    dry_run: NotRequired[bool]
