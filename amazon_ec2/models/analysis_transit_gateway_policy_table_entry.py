from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .port_range import PortRange, PortRangeDict


class AnalysisTransitGatewayPolicyTableEntry(SdkBaseModel):
    rule_number: Optional[int] = Field(default=UNSET, alias="RuleNumber")
    """The rule number for the policy table entry. Entries are evaluated in ascending order of rule number."""

    protocol: Optional[str] = Field(default=UNSET, alias="Protocol")
    """The protocol number. A value of -1 means that the entry matches all protocols."""

    source_cidr: Optional[str] = Field(default=UNSET, alias="SourceCidr")
    """The source CIDR block. If this value is not present, the entry matches any source address."""

    destination_cidr: Optional[str] = Field(default=UNSET, alias="DestinationCidr")
    """The destination CIDR block. If this value is not present, the entry matches any destination address."""

    source_port_range: Optional[PortRange] = Field(default=UNSET, alias="SourcePortRange")
    destination_port_range: Optional[PortRange] = Field(default=UNSET, alias="DestinationPortRange")
    target_route_table_id: Optional[str] = Field(default=UNSET, alias="TargetRouteTableId")
    """The ID of the transit gateway route table to which the entry routes matching traffic."""


class AnalysisTransitGatewayPolicyTableEntryDict(TypedDict):
    rule_number: NotRequired[int]
    protocol: NotRequired[str]
    source_cidr: NotRequired[str]
    destination_cidr: NotRequired[str]
    source_port_range: NotRequired[PortRangeDict]
    destination_port_range: NotRequired[PortRangeDict]
    target_route_table_id: NotRequired[str]
