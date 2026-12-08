from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .transit_gateway_policy_rule_meta_data import (
    TransitGatewayPolicyRuleMetaData,
    TransitGatewayPolicyRuleMetaDataDict,
)


class TransitGatewayPolicyRule(SdkBaseModel):
    source_cidr_block: Optional[str] = Field(default=UNSET, alias="SourceCidrBlock")
    """The source CIDR block for the transit gateway policy rule."""

    source_port_range: Optional[str] = Field(default=UNSET, alias="SourcePortRange")
    """The source port or port range for the transit gateway policy rule."""

    destination_cidr_block: Optional[str] = Field(default=UNSET, alias="DestinationCidrBlock")
    """The destination CIDR block for the transit gateway policy rule."""

    destination_port_range: Optional[str] = Field(default=UNSET, alias="DestinationPortRange")
    """The destination port or port range for the transit gateway policy rule."""

    protocol: Optional[str] = Field(default=UNSET, alias="Protocol")
    """The protocol used by the transit gateway policy rule."""

    meta_data: Optional[TransitGatewayPolicyRuleMetaData] = Field(default=UNSET, alias="MetaData")


class TransitGatewayPolicyRuleDict(TypedDict):
    source_cidr_block: NotRequired[str]
    source_port_range: NotRequired[str]
    destination_cidr_block: NotRequired[str]
    destination_port_range: NotRequired[str]
    protocol: NotRequired[str]
    meta_data: NotRequired[TransitGatewayPolicyRuleMetaDataDict]
