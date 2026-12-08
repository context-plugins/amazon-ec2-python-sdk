from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .referenced_security_group import ReferencedSecurityGroup, ReferencedSecurityGroupDict
from .tag_model import TagModel, TagModelDict


class SecurityGroupRule(SdkBaseModel):
    security_group_rule_id: Optional[str] = Field(default=UNSET, alias="SecurityGroupRuleId")
    """The ID of the security group rule."""

    group_id: Optional[str] = Field(default=UNSET, alias="GroupId")
    """The ID of the security group."""

    group_owner_id: Optional[str] = Field(default=UNSET, alias="GroupOwnerId")
    """The ID of the Amazon Web Services account that owns the security group."""

    is_egress: Optional[bool] = Field(default=UNSET, alias="IsEgress")
    """Indicates whether the security group rule is an outbound rule."""

    ip_protocol: Optional[str] = Field(default=UNSET, alias="IpProtocol")
    """The IP protocol name (tcp, udp, icmp, icmpv6) or number (see Protocol Numbers). Use -1 to specify all
    protocols."""

    from_port: Optional[int] = Field(default=UNSET, alias="FromPort")
    """If the protocol is TCP or UDP, this is the start of the port range. If the protocol is ICMP or ICMPv6, this is
    the ICMP type or -1 (all ICMP types)."""

    to_port: Optional[int] = Field(default=UNSET, alias="ToPort")
    """If the protocol is TCP or UDP, this is the end of the port range. If the protocol is ICMP or ICMPv6, this is the
    ICMP code or -1 (all ICMP codes). If the start port is -1 (all ICMP types), then the end port must be -1 (all ICMP
    codes)."""

    cidr_ipv4: Optional[str] = Field(default=UNSET, alias="CidrIpv4")
    """The IPv4 CIDR range."""

    cidr_ipv6: Optional[str] = Field(default=UNSET, alias="CidrIpv6")
    """The IPv6 CIDR range."""

    prefix_list_id: Optional[str] = Field(default=UNSET, alias="PrefixListId")
    """The ID of the prefix list."""

    referenced_group_info: Optional[ReferencedSecurityGroup] = Field(default=UNSET, alias="ReferencedGroupInfo")
    description: Optional[str] = Field(default=UNSET, alias="Description")
    """The security group rule description."""

    tags: Optional[list[TagModel]] = Field(default=UNSET, alias="Tags")
    """The tags applied to the security group rule."""

    security_group_rule_arn: Optional[str] = Field(default=UNSET, alias="SecurityGroupRuleArn")
    """The ARN of the security group rule."""


class SecurityGroupRuleDict(TypedDict):
    security_group_rule_id: NotRequired[str]
    group_id: NotRequired[str]
    group_owner_id: NotRequired[str]
    is_egress: NotRequired[bool]
    ip_protocol: NotRequired[str]
    from_port: NotRequired[int]
    to_port: NotRequired[int]
    cidr_ipv4: NotRequired[str]
    cidr_ipv6: NotRequired[str]
    prefix_list_id: NotRequired[str]
    referenced_group_info: NotRequired[ReferencedSecurityGroupDict]
    description: NotRequired[str]
    tags: NotRequired[list[TagModelDict]]
    security_group_rule_arn: NotRequired[str]
