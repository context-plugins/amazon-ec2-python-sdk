from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.state_amazon_elastic_compute_cloud_local_gateway_route_api import (
    StateAmazonElasticComputeCloudLocalGatewayRouteApiOrStr,
)
from .enums.type_transit_gateway_route import TypeTransitGatewayRouteOrStr
from .transit_gateway_route_attachment import TransitGatewayRouteAttachment, TransitGatewayRouteAttachmentDict


class TransitGatewayRouteAmazonElasticComputeCloudTransitGatewayRouteApi(SdkBaseModel):
    destination_cidr_block: Optional[str] = Field(default=UNSET, alias="DestinationCidrBlock")
    """The CIDR block used for destination matches."""

    prefix_list_id: Optional[str] = Field(default=UNSET, alias="PrefixListId")
    """The ID of the prefix list used for destination matches."""

    transit_gateway_route_table_announcement_id: Optional[str] = Field(
        default=UNSET, alias="TransitGatewayRouteTableAnnouncementId"
    )
    """The ID of the transit gateway route table announcement."""

    transit_gateway_attachments: Optional[list[TransitGatewayRouteAttachment]] = Field(
        default=UNSET, alias="TransitGatewayAttachments"
    )
    """The attachments."""

    type_: Optional[TypeTransitGatewayRouteOrStr] = Field(default=UNSET, alias="Type")
    """The route type."""

    state: Optional[StateAmazonElasticComputeCloudLocalGatewayRouteApiOrStr] = Field(default=UNSET, alias="State")
    """The state of the route."""


class TransitGatewayRouteAmazonElasticComputeCloudTransitGatewayRouteApiDict(TypedDict):
    destination_cidr_block: NotRequired[str]
    prefix_list_id: NotRequired[str]
    transit_gateway_route_table_announcement_id: NotRequired[str]
    transit_gateway_attachments: NotRequired[list[TransitGatewayRouteAttachmentDict]]
    type_: NotRequired[TypeTransitGatewayRouteOrStr]
    state: NotRequired[StateAmazonElasticComputeCloudLocalGatewayRouteApiOrStr]
