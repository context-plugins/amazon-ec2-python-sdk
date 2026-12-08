from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.state_transit_gateway_nat_rule import StateTransitGatewayNatRuleOrStr


class TransitGatewayNatRule(SdkBaseModel):
    rule_number: Optional[int] = Field(default=UNSET, alias="RuleNumber")
    """The rule number."""

    match_source_cidr: Optional[str] = Field(default=UNSET, alias="MatchSourceCidr")
    """The IPv4 CIDR block of the source addresses to translate."""

    nat_cidr: Optional[str] = Field(default=UNSET, alias="NatCidr")
    """The IPv4 CIDR block that the transit gateway translates the source addresses to."""

    state: Optional[StateTransitGatewayNatRuleOrStr] = Field(default=UNSET, alias="State")
    """The state of the NAT gateway rule. The possible values are: pending - The transit gateway is applying a change to
    the rule. activated - The rule is in effect because NAT gateway support is enabled for the attachment. deactivated -
    The rule isn't in effect because NAT gateway support is disabled for the attachment."""


class TransitGatewayNatRuleDict(TypedDict):
    rule_number: NotRequired[int]
    match_source_cidr: NotRequired[str]
    nat_cidr: NotRequired[str]
    state: NotRequired[StateTransitGatewayNatRuleOrStr]
