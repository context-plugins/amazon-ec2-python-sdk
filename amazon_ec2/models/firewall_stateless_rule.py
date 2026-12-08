from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .port_range import PortRange, PortRangeDict


class FirewallStatelessRule(SdkBaseModel):
    rule_group_arn: Optional[str] = Field(default=UNSET, alias="RuleGroupArn")
    """The ARN of the stateless rule group."""

    sources: Optional[list[str]] = Field(default=UNSET, alias="Sources")
    """The source IP addresses, in CIDR notation."""

    destinations: Optional[list[str]] = Field(default=UNSET, alias="Destinations")
    """The destination IP addresses, in CIDR notation."""

    source_ports: Optional[list[PortRange]] = Field(default=UNSET, alias="SourcePorts")
    """The source ports."""

    destination_ports: Optional[list[PortRange]] = Field(default=UNSET, alias="DestinationPorts")
    """The destination ports."""

    protocols: Optional[list[int]] = Field(default=UNSET, alias="Protocols")
    """The protocols."""

    rule_action: Optional[str] = Field(default=UNSET, alias="RuleAction")
    """The rule action. The possible values are pass, drop, and forward_to_site."""

    priority: Optional[int] = Field(default=UNSET, alias="Priority")
    """The rule priority."""


class FirewallStatelessRuleDict(TypedDict):
    rule_group_arn: NotRequired[str]
    sources: NotRequired[list[str]]
    destinations: NotRequired[list[str]]
    source_ports: NotRequired[list[PortRangeDict]]
    destination_ports: NotRequired[list[PortRangeDict]]
    protocols: NotRequired[list[int]]
    rule_action: NotRequired[str]
    priority: NotRequired[int]
