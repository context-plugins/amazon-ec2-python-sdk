from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .client_vpn_route_status import ClientVpnRouteStatus, ClientVpnRouteStatusDict


class ClientVpnRoute(SdkBaseModel):
    client_vpn_endpoint_id: Optional[str] = Field(default=UNSET, alias="ClientVpnEndpointId")
    """The ID of the Client VPN endpoint with which the route is associated."""

    destination_cidr: Optional[str] = Field(default=UNSET, alias="DestinationCidr")
    """The IPv4 address range, in CIDR notation, of the route destination."""

    target_subnet: Optional[str] = Field(default=UNSET, alias="TargetSubnet")
    """The ID of the subnet through which traffic is routed."""

    type_: Optional[str] = Field(default=UNSET, alias="Type")
    """The route type."""

    origin: Optional[str] = Field(default=UNSET, alias="Origin")
    """Indicates how the route was associated with the Client VPN endpoint. associate indicates that the route was
    automatically added when the target network was associated with the Client VPN endpoint. add-route indicates that
    the route was manually added using the CreateClientVpnRoute action."""

    status: Optional[ClientVpnRouteStatus] = Field(default=UNSET, alias="Status")
    description: Optional[str] = Field(default=UNSET, alias="Description")
    """A brief description of the route."""

    transit_gateway_attachment_id: Optional[str] = Field(default=UNSET, alias="TransitGatewayAttachmentId")
    """The ID of the Transit Gateway attachment, if the route targets a Transit Gateway."""


class ClientVpnRouteDict(TypedDict):
    client_vpn_endpoint_id: NotRequired[str]
    destination_cidr: NotRequired[str]
    target_subnet: NotRequired[str]
    type_: NotRequired[str]
    origin: NotRequired[str]
    status: NotRequired[ClientVpnRouteStatusDict]
    description: NotRequired[str]
    transit_gateway_attachment_id: NotRequired[str]
