from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.rule_action import RuleActionOrStr
from .icmp_type_code import IcmpTypeCode, IcmpTypeCodeDict
from .port_range import PortRange, PortRangeDict


class NetworkAclEntry(SdkBaseModel):
    cidr_block: Optional[str] = Field(default=UNSET, alias="CidrBlock")
    """The IPv4 network range to allow or deny, in CIDR notation."""

    egress: Optional[bool] = Field(default=UNSET, alias="Egress")
    """Indicates whether the rule is an egress rule (applied to traffic leaving the subnet)."""

    icmp_type_code: Optional[IcmpTypeCode] = Field(default=UNSET, alias="IcmpTypeCode")
    ipv6_cidr_block: Optional[str] = Field(default=UNSET, alias="Ipv6CidrBlock")
    """The IPv6 network range to allow or deny, in CIDR notation."""

    port_range: Optional[PortRange] = Field(default=UNSET, alias="PortRange")
    protocol: Optional[str] = Field(default=UNSET, alias="Protocol")
    """The protocol number. A value of "-1" means all protocols."""

    rule_action: Optional[RuleActionOrStr] = Field(default=UNSET, alias="RuleAction")
    """Indicates whether to allow or deny the traffic that matches the rule."""

    rule_number: Optional[int] = Field(default=UNSET, alias="RuleNumber")
    """The rule number for the entry. ACL entries are processed in ascending order by rule number."""


class NetworkAclEntryDict(TypedDict):
    cidr_block: NotRequired[str]
    egress: NotRequired[bool]
    icmp_type_code: NotRequired[IcmpTypeCodeDict]
    ipv6_cidr_block: NotRequired[str]
    port_range: NotRequired[PortRangeDict]
    protocol: NotRequired[str]
    rule_action: NotRequired[RuleActionOrStr]
    rule_number: NotRequired[int]
