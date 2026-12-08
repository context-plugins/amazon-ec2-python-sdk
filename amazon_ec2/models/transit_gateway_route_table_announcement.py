from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .enums.announcement_direction import AnnouncementDirectionOrStr
from .enums.state_amazon_elastic_compute_cloud_transit_gateway_route_table_announcement_api import (
    StateAmazonElasticComputeCloudTransitGatewayRouteTableAnnouncementApiOrStr,
)
from .tag_model import TagModel, TagModelDict


class TransitGatewayRouteTableAnnouncement(SdkBaseModel):
    transit_gateway_route_table_announcement_id: Optional[str] = Field(
        default=UNSET, alias="TransitGatewayRouteTableAnnouncementId"
    )
    """The ID of the transit gateway route table announcement."""

    transit_gateway_id: Optional[str] = Field(default=UNSET, alias="TransitGatewayId")
    """The ID of the transit gateway."""

    core_network_id: Optional[str] = Field(default=UNSET, alias="CoreNetworkId")
    """The ID of the core network for the transit gateway route table announcement."""

    peer_transit_gateway_id: Optional[str] = Field(default=UNSET, alias="PeerTransitGatewayId")
    """The ID of the peer transit gateway."""

    peer_core_network_id: Optional[str] = Field(default=UNSET, alias="PeerCoreNetworkId")
    """The ID of the core network ID for the peer."""

    peering_attachment_id: Optional[str] = Field(default=UNSET, alias="PeeringAttachmentId")
    """The ID of the peering attachment."""

    announcement_direction: Optional[AnnouncementDirectionOrStr] = Field(default=UNSET, alias="AnnouncementDirection")
    """The direction for the route table announcement."""

    transit_gateway_route_table_id: Optional[str] = Field(default=UNSET, alias="TransitGatewayRouteTableId")
    """The ID of the transit gateway route table."""

    state: Optional[StateAmazonElasticComputeCloudTransitGatewayRouteTableAnnouncementApiOrStr] = Field(
        default=UNSET, alias="State"
    )
    """The state of the transit gateway announcement."""

    creation_time: Optional[RFC3339DateTime] = Field(default=UNSET, alias="CreationTime")
    """The timestamp when the transit gateway route table announcement was created."""

    tags: Optional[list[TagModel]] = Field(default=UNSET, alias="Tags")
    """The key-value pairs associated with the route table announcement."""


class TransitGatewayRouteTableAnnouncementDict(TypedDict):
    transit_gateway_route_table_announcement_id: NotRequired[str]
    transit_gateway_id: NotRequired[str]
    core_network_id: NotRequired[str]
    peer_transit_gateway_id: NotRequired[str]
    peer_core_network_id: NotRequired[str]
    peering_attachment_id: NotRequired[str]
    announcement_direction: NotRequired[AnnouncementDirectionOrStr]
    transit_gateway_route_table_id: NotRequired[str]
    state: NotRequired[StateAmazonElasticComputeCloudTransitGatewayRouteTableAnnouncementApiOrStr]
    creation_time: NotRequired[RFC3339DateTime]
    tags: NotRequired[list[TagModelDict]]
