from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .port_range import PortRange, PortRangeDict


class AnalysisSecurityGroupRule(SdkBaseModel):
    cidr: Optional[str] = Field(default=UNSET, alias="Cidr")
    """The IPv4 address range, in CIDR notation."""

    direction: Optional[str] = Field(default=UNSET, alias="Direction")
    """The direction. The following are the possible values: egress ingress"""

    security_group_id: Optional[str] = Field(default=UNSET, alias="SecurityGroupId")
    """The security group ID."""

    port_range: Optional[PortRange] = Field(default=UNSET, alias="PortRange")
    prefix_list_id: Optional[str] = Field(default=UNSET, alias="PrefixListId")
    """The prefix list ID."""

    protocol: Optional[str] = Field(default=UNSET, alias="Protocol")
    """The protocol name."""


class AnalysisSecurityGroupRuleDict(TypedDict):
    cidr: NotRequired[str]
    direction: NotRequired[str]
    security_group_id: NotRequired[str]
    port_range: NotRequired[PortRangeDict]
    prefix_list_id: NotRequired[str]
    protocol: NotRequired[str]
