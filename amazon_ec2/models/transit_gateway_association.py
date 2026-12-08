from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.resource_type_vpn import ResourceTypeVpnOrStr
from .enums.state_associating import StateAssociatingOrStr


class TransitGatewayAssociation(SdkBaseModel):
    transit_gateway_route_table_id: Optional[str] = Field(default=UNSET, alias="TransitGatewayRouteTableId")
    """The ID of the transit gateway route table."""

    transit_gateway_attachment_id: Optional[str] = Field(default=UNSET, alias="TransitGatewayAttachmentId")
    """The ID of the attachment."""

    resource_id: Optional[str] = Field(default=UNSET, alias="ResourceId")
    """The ID of the resource."""

    resource_type: Optional[ResourceTypeVpnOrStr] = Field(default=UNSET, alias="ResourceType")
    """The resource type. Note that the tgw-peering resource type has been deprecated."""

    state: Optional[StateAssociatingOrStr] = Field(default=UNSET, alias="State")
    """The state of the association."""


class TransitGatewayAssociationDict(TypedDict):
    transit_gateway_route_table_id: NotRequired[str]
    transit_gateway_attachment_id: NotRequired[str]
    resource_id: NotRequired[str]
    resource_type: NotRequired[ResourceTypeVpnOrStr]
    state: NotRequired[StateAssociatingOrStr]
