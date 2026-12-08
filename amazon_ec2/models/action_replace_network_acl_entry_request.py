from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.rule_action import RuleActionOrStr
from .icmp_type_code import IcmpTypeCode, IcmpTypeCodeDict
from .port_range import PortRange, PortRangeDict


class ActionReplaceNetworkAclEntryRequest(SdkBaseModel):
    action: Literal["ReplaceNetworkAclEntry"] = Field(default="ReplaceNetworkAclEntry", alias="Action")
    version: Literal["2016-11-15"] = Field(default="2016-11-15", alias="Version")
    dry_run: Optional[bool] = Field(default=UNSET, alias="DryRun")
    """Checks whether you have the required permissions for the action, without actually making the request, and
    provides an error response. If you have the required permissions, the error response is DryRunOperation. Otherwise,
    it is UnauthorizedOperation."""

    network_acl_id: str = Field(alias="NetworkAclId")
    """The ID of the ACL."""

    rule_number: int = Field(alias="RuleNumber")
    """The rule number of the entry to replace."""

    protocol: str = Field(alias="Protocol")
    """The protocol number. A value of "-1" means all protocols. If you specify "-1" or a protocol number other than "6"
    (TCP), "17" (UDP), or "1" (ICMP), traffic on all ports is allowed, regardless of any ports or ICMP types or codes
    that you specify. If you specify protocol "58" (ICMPv6) and specify an IPv4 CIDR block, traffic for all ICMP types
    and codes allowed, regardless of any that you specify. If you specify protocol "58" (ICMPv6) and specify an IPv6
    CIDR block, you must specify an ICMP type and code."""

    rule_action: RuleActionOrStr = Field(alias="RuleAction")
    """Indicates whether to allow or deny the traffic that matches the rule."""

    egress: bool = Field(alias="Egress")
    """Indicates whether to replace the egress rule. Default: If no value is specified, we replace the ingress rule."""

    cidr_block: Optional[str] = Field(default=UNSET, alias="CidrBlock")
    """The IPv4 network range to allow or deny, in CIDR notation (for example 172.16.0.0/24)."""

    ipv6_cidr_block: Optional[str] = Field(default=UNSET, alias="Ipv6CidrBlock")
    """The IPv6 network range to allow or deny, in CIDR notation (for example 2001:bd8:1234:1a00::/64)."""

    icmp_type_code: Optional[IcmpTypeCode] = Field(default=UNSET, alias="IcmpTypeCode")
    port_range: Optional[PortRange] = Field(default=UNSET, alias="PortRange")


class ActionReplaceNetworkAclEntryRequestDict(TypedDict):
    action: Literal["ReplaceNetworkAclEntry"]
    version: Literal["2016-11-15"]
    dry_run: NotRequired[bool]
    network_acl_id: str
    rule_number: int
    protocol: str
    rule_action: RuleActionOrStr
    egress: bool
    cidr_block: NotRequired[str]
    ipv6_cidr_block: NotRequired[str]
    icmp_type_code: NotRequired[IcmpTypeCodeDict]
    port_range: NotRequired[PortRangeDict]
