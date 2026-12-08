from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .port_range import PortRange, PortRangeDict


class AnalysisAclRule(SdkBaseModel):
    cidr: Optional[str] = Field(default=UNSET, alias="Cidr")
    """The IPv4 address range, in CIDR notation."""

    egress: Optional[bool] = Field(default=UNSET, alias="Egress")
    """Indicates whether the rule is an outbound rule."""

    port_range: Optional[PortRange] = Field(default=UNSET, alias="PortRange")
    protocol: Optional[str] = Field(default=UNSET, alias="Protocol")
    """The protocol."""

    rule_action: Optional[str] = Field(default=UNSET, alias="RuleAction")
    """Indicates whether to allow or deny traffic that matches the rule."""

    rule_number: Optional[int] = Field(default=UNSET, alias="RuleNumber")
    """The rule number."""


class AnalysisAclRuleDict(TypedDict):
    cidr: NotRequired[str]
    egress: NotRequired[bool]
    port_range: NotRequired[PortRangeDict]
    protocol: NotRequired[str]
    rule_action: NotRequired[str]
    rule_number: NotRequired[int]
