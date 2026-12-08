from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.resource_type_vpn import ResourceTypeVpnOrStr
from .enums.state_amazon_elastic_compute_cloud_transit_gateway_route_table_propagation_api import (
    StateAmazonElasticComputeCloudTransitGatewayRouteTablePropagationApiOrStr,
)


class TransitGatewayPropagation(SdkBaseModel):
    transit_gateway_attachment_id: Optional[str] = Field(default=UNSET, alias="TransitGatewayAttachmentId")
    """The ID of the attachment."""

    resource_id: Optional[str] = Field(default=UNSET, alias="ResourceId")
    """The ID of the resource."""

    resource_type: Optional[ResourceTypeVpnOrStr] = Field(default=UNSET, alias="ResourceType")
    """The resource type. Note that the tgw-peering resource type has been deprecated."""

    transit_gateway_route_table_id: Optional[str] = Field(default=UNSET, alias="TransitGatewayRouteTableId")
    """The ID of the transit gateway route table."""

    state: Optional[StateAmazonElasticComputeCloudTransitGatewayRouteTablePropagationApiOrStr] = Field(
        default=UNSET, alias="State"
    )
    """The state."""

    transit_gateway_route_table_announcement_id: Optional[str] = Field(
        default=UNSET, alias="TransitGatewayRouteTableAnnouncementId"
    )
    """The ID of the transit gateway route table announcement."""


class TransitGatewayPropagationDict(TypedDict):
    transit_gateway_attachment_id: NotRequired[str]
    resource_id: NotRequired[str]
    resource_type: NotRequired[ResourceTypeVpnOrStr]
    transit_gateway_route_table_id: NotRequired[str]
    state: NotRequired[StateAmazonElasticComputeCloudTransitGatewayRouteTablePropagationApiOrStr]
    transit_gateway_route_table_announcement_id: NotRequired[str]
