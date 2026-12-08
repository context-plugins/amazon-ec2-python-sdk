from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .transit_gateway_request_policy_rule_meta_data import (
    TransitGatewayRequestPolicyRuleMetaData,
    TransitGatewayRequestPolicyRuleMetaDataDict,
)


class TransitGatewayRequestPolicyRule(SdkBaseModel):
    source_cidr_block: Optional[str] = Field(default=UNSET, alias="SourceCidrBlock")
    """The source CIDR block for the policy rule."""

    source_port_range: Optional[str] = Field(default=UNSET, alias="SourcePortRange")
    """The source port or port range for the policy rule. You can specify a port range only when Protocol is 6 (TCP) or
    17 (UDP); for all other protocols, this value must be *."""

    destination_cidr_block: Optional[str] = Field(default=UNSET, alias="DestinationCidrBlock")
    """The destination CIDR block for the policy rule."""

    destination_port_range: Optional[str] = Field(default=UNSET, alias="DestinationPortRange")
    """The destination port or port range for the policy rule. You can specify a port range only when Protocol is 6
    (TCP) or 17 (UDP); for all other protocols, this value must be *."""

    protocol: Optional[str] = Field(default=UNSET, alias="Protocol")
    """The protocol for the policy rule. Valid values are 1 (ICMP), 6 (TCP), 17 (UDP), 47 (GRE), or * for all
    protocols."""

    meta_data: Optional[TransitGatewayRequestPolicyRuleMetaData] = Field(default=UNSET, alias="MetaData")


class TransitGatewayRequestPolicyRuleDict(TypedDict):
    source_cidr_block: NotRequired[str]
    source_port_range: NotRequired[str]
    destination_cidr_block: NotRequired[str]
    destination_port_range: NotRequired[str]
    protocol: NotRequired[str]
    meta_data: NotRequired[TransitGatewayRequestPolicyRuleMetaDataDict]
