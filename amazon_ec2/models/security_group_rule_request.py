from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class SecurityGroupRuleRequest(SdkBaseModel):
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
    """The IPv4 CIDR range. To specify a single IPv4 address, use the /32 prefix length."""

    cidr_ipv6: Optional[str] = Field(default=UNSET, alias="CidrIpv6")
    """The IPv6 CIDR range. To specify a single IPv6 address, use the /128 prefix length."""

    prefix_list_id: Optional[str] = Field(default=UNSET, alias="PrefixListId")
    """The ID of the prefix list."""

    referenced_group_id: Optional[str] = Field(default=UNSET, alias="ReferencedGroupId")
    """The ID of the security group that is referenced in the security group rule."""

    description: Optional[str] = Field(default=UNSET, alias="Description")
    """The description of the security group rule."""


class SecurityGroupRuleRequestDict(TypedDict):
    ip_protocol: NotRequired[str]
    from_port: NotRequired[int]
    to_port: NotRequired[int]
    cidr_ipv4: NotRequired[str]
    cidr_ipv6: NotRequired[str]
    prefix_list_id: NotRequired[str]
    referenced_group_id: NotRequired[str]
    description: NotRequired[str]
