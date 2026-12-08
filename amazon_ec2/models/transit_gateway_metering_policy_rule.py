from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.destination_transit_gateway_attachment_type_transit_gateway_metering_policy_rule import (
    DestinationTransitGatewayAttachmentTypeTransitGatewayMeteringPolicyRuleOrStr,
)
from .enums.source_transit_gateway_attachment_type_transit_gateway_metering_policy_rule import (
    SourceTransitGatewayAttachmentTypeTransitGatewayMeteringPolicyRuleOrStr,
)


class TransitGatewayMeteringPolicyRule(SdkBaseModel):
    source_transit_gateway_attachment_id: Optional[str] = Field(default=UNSET, alias="SourceTransitGatewayAttachmentId")
    """The ID of the source transit gateway attachment."""

    source_transit_gateway_attachment_type: Optional[
        SourceTransitGatewayAttachmentTypeTransitGatewayMeteringPolicyRuleOrStr
    ] = Field(default=UNSET, alias="SourceTransitGatewayAttachmentType")
    """The type of the source transit gateway attachment. Note that the tgw-peering resource type has been deprecated.
    To configure metering policies for Connect, use the transport attachment type."""

    source_cidr_block: Optional[str] = Field(default=UNSET, alias="SourceCidrBlock")
    """The source CIDR block for the rule."""

    source_port_range: Optional[str] = Field(default=UNSET, alias="SourcePortRange")
    """The source port range for the rule."""

    destination_transit_gateway_attachment_id: Optional[str] = Field(
        default=UNSET, alias="DestinationTransitGatewayAttachmentId"
    )
    """The ID of the destination transit gateway attachment."""

    destination_transit_gateway_attachment_type: Optional[
        DestinationTransitGatewayAttachmentTypeTransitGatewayMeteringPolicyRuleOrStr
    ] = Field(default=UNSET, alias="DestinationTransitGatewayAttachmentType")
    """The type of the destination transit gateway attachment. Note that the tgw-peering resource type has been
    deprecated. To configure metering policies for Connect, use the transport attachment type."""

    destination_cidr_block: Optional[str] = Field(default=UNSET, alias="DestinationCidrBlock")
    """The destination CIDR block for the rule."""

    destination_port_range: Optional[str] = Field(default=UNSET, alias="DestinationPortRange")
    """The destination port range for the rule."""

    protocol: Optional[str] = Field(default=UNSET, alias="Protocol")
    """The protocol for the rule (1, 6, 17, etc.)."""


class TransitGatewayMeteringPolicyRuleDict(TypedDict):
    source_transit_gateway_attachment_id: NotRequired[str]
    source_transit_gateway_attachment_type: NotRequired[
        SourceTransitGatewayAttachmentTypeTransitGatewayMeteringPolicyRuleOrStr
    ]
    source_cidr_block: NotRequired[str]
    source_port_range: NotRequired[str]
    destination_transit_gateway_attachment_id: NotRequired[str]
    destination_transit_gateway_attachment_type: NotRequired[
        DestinationTransitGatewayAttachmentTypeTransitGatewayMeteringPolicyRuleOrStr
    ]
    destination_cidr_block: NotRequired[str]
    destination_port_range: NotRequired[str]
    protocol: NotRequired[str]
