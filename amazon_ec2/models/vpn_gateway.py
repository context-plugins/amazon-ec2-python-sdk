from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.state_vpn_gateway import StateVpnGatewayOrStr
from .enums.type_amazon_elastic_compute_cloud_vpn_gateway_api import TypeAmazonElasticComputeCloudVpnGatewayApiOrStr
from .tag_model import TagModel, TagModelDict
from .vpc_attachment import VpcAttachment, VpcAttachmentDict


class VpnGateway(SdkBaseModel):
    amazon_side_asn: Optional[int] = Field(default=UNSET, alias="AmazonSideAsn")
    """The private Autonomous System Number (ASN) for the Amazon side of a BGP session."""

    tags: Optional[list[TagModel]] = Field(default=UNSET, alias="Tags")
    """Any tags assigned to the virtual private gateway."""

    vpn_gateway_id: Optional[str] = Field(default=UNSET, alias="VpnGatewayId")
    """The ID of the virtual private gateway."""

    state: Optional[StateVpnGatewayOrStr] = Field(default=UNSET, alias="State")
    """The current state of the virtual private gateway."""

    type_: Optional[TypeAmazonElasticComputeCloudVpnGatewayApiOrStr] = Field(default=UNSET, alias="Type")
    """The type of VPN connection the virtual private gateway supports."""

    availability_zone: Optional[str] = Field(default=UNSET, alias="AvailabilityZone")
    """The Availability Zone where the virtual private gateway was created, if applicable. This field may be empty or
    not returned."""

    vpc_attachments: Optional[list[VpcAttachment]] = Field(default=UNSET, alias="VpcAttachments")
    """Any VPCs attached to the virtual private gateway."""


class VpnGatewayDict(TypedDict):
    amazon_side_asn: NotRequired[int]
    tags: NotRequired[list[TagModelDict]]
    vpn_gateway_id: NotRequired[str]
    state: NotRequired[StateVpnGatewayOrStr]
    type_: NotRequired[TypeAmazonElasticComputeCloudVpnGatewayApiOrStr]
    availability_zone: NotRequired[str]
    vpc_attachments: NotRequired[list[VpcAttachmentDict]]
