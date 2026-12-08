from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class TransitGatewayNatRuleRequest(SdkBaseModel):
    rule_number: Optional[int] = Field(default=UNSET, alias="RuleNumber")
    """The rule number. Valid values are 1 to 32766. Each rule number must be unique within the request."""

    match_source_cidr: Optional[str] = Field(default=UNSET, alias="MatchSourceCidr")
    """The IPv4 CIDR block of the source addresses to translate. The CIDR block can't overlap the multicast range
    (224.0.0.0/4) or the link-local range (169.254.0.0/16)."""

    nat_cidr: Optional[str] = Field(default=UNSET, alias="NatCidr")
    """The IPv4 CIDR block to translate the source addresses to. The CIDR block must be in a private (RFC 1918) or
    shared address space (RFC 6598) range, and must have the same prefix length as MatchSourceCidr. The CIDR blocks in
    the rules for an attachment can't overlap each other."""


class TransitGatewayNatRuleRequestDict(TypedDict):
    rule_number: NotRequired[int]
    match_source_cidr: NotRequired[str]
    nat_cidr: NotRequired[str]
