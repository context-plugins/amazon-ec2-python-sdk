from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.resource_type_transit_gateway_route_table_propagation import (
    ResourceTypeTransitGatewayRouteTablePropagationOrStr,
)
from .enums.state_transit_gateway_route_table_propagation import StateTransitGatewayRouteTablePropagationOrStr


class TransitGatewayRouteTablePropagation(SdkBaseModel):
    transit_gateway_attachment_id: Optional[str] = Field(default=UNSET, alias="TransitGatewayAttachmentId")
    """The ID of the attachment."""

    resource_id: Optional[str] = Field(default=UNSET, alias="ResourceId")
    """The ID of the resource."""

    resource_type: Optional[ResourceTypeTransitGatewayRouteTablePropagationOrStr] = Field(
        default=UNSET, alias="ResourceType"
    )
    """The type of resource. Note that the tgw-peering resource type has been deprecated."""

    state: Optional[StateTransitGatewayRouteTablePropagationOrStr] = Field(default=UNSET, alias="State")
    """The state of the resource."""

    transit_gateway_route_table_announcement_id: Optional[str] = Field(
        default=UNSET, alias="TransitGatewayRouteTableAnnouncementId"
    )
    """The ID of the transit gateway route table announcement."""


class TransitGatewayRouteTablePropagationDict(TypedDict):
    transit_gateway_attachment_id: NotRequired[str]
    resource_id: NotRequired[str]
    resource_type: NotRequired[ResourceTypeTransitGatewayRouteTablePropagationOrStr]
    state: NotRequired[StateTransitGatewayRouteTablePropagationOrStr]
    transit_gateway_route_table_announcement_id: NotRequired[str]
