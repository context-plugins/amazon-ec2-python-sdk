from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .port_range import PortRange, PortRangeDict


class FirewallStatefulRule(SdkBaseModel):
    rule_group_arn: Optional[str] = Field(default=UNSET, alias="RuleGroupArn")
    """The ARN of the stateful rule group."""

    sources: Optional[list[str]] = Field(default=UNSET, alias="Sources")
    """The source IP addresses, in CIDR notation."""

    destinations: Optional[list[str]] = Field(default=UNSET, alias="Destinations")
    """The destination IP addresses, in CIDR notation."""

    source_ports: Optional[list[PortRange]] = Field(default=UNSET, alias="SourcePorts")
    """The source ports."""

    destination_ports: Optional[list[PortRange]] = Field(default=UNSET, alias="DestinationPorts")
    """The destination ports."""

    protocol: Optional[str] = Field(default=UNSET, alias="Protocol")
    """The protocol."""

    rule_action: Optional[str] = Field(default=UNSET, alias="RuleAction")
    """The rule action. The possible values are pass, drop, and alert."""

    direction: Optional[str] = Field(default=UNSET, alias="Direction")
    """The direction. The possible values are FORWARD and ANY."""


class FirewallStatefulRuleDict(TypedDict):
    rule_group_arn: NotRequired[str]
    sources: NotRequired[list[str]]
    destinations: NotRequired[list[str]]
    source_ports: NotRequired[list[PortRangeDict]]
    destination_ports: NotRequired[list[PortRangeDict]]
    protocol: NotRequired[str]
    rule_action: NotRequired[str]
    direction: NotRequired[str]
