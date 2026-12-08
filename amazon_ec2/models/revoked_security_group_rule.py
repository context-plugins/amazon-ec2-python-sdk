from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class RevokedSecurityGroupRule(SdkBaseModel):
    security_group_rule_id: Optional[str] = Field(default=UNSET, alias="SecurityGroupRuleId")
    """A security group rule ID."""

    group_id: Optional[str] = Field(default=UNSET, alias="GroupId")
    """A security group ID."""

    is_egress: Optional[bool] = Field(default=UNSET, alias="IsEgress")
    """Defines if a security group rule is an outbound rule."""

    ip_protocol: Optional[str] = Field(default=UNSET, alias="IpProtocol")
    """The security group rule's protocol."""

    from_port: Optional[int] = Field(default=UNSET, alias="FromPort")
    """The 'from' port number of the security group rule."""

    to_port: Optional[int] = Field(default=UNSET, alias="ToPort")
    """The 'to' port number of the security group rule."""

    cidr_ipv4: Optional[str] = Field(default=UNSET, alias="CidrIpv4")
    """The IPv4 CIDR of the traffic source."""

    cidr_ipv6: Optional[str] = Field(default=UNSET, alias="CidrIpv6")
    """The IPv6 CIDR of the traffic source."""

    prefix_list_id: Optional[str] = Field(default=UNSET, alias="PrefixListId")
    """The ID of a prefix list that's the traffic source."""

    referenced_group_id: Optional[str] = Field(default=UNSET, alias="ReferencedGroupId")
    """The ID of a referenced security group."""

    description: Optional[str] = Field(default=UNSET, alias="Description")
    """A description of the revoked security group rule."""


class RevokedSecurityGroupRuleDict(TypedDict):
    security_group_rule_id: NotRequired[str]
    group_id: NotRequired[str]
    is_egress: NotRequired[bool]
    ip_protocol: NotRequired[str]
    from_port: NotRequired[int]
    to_port: NotRequired[int]
    cidr_ipv4: NotRequired[str]
    cidr_ipv6: NotRequired[str]
    prefix_list_id: NotRequired[str]
    referenced_group_id: NotRequired[str]
    description: NotRequired[str]
