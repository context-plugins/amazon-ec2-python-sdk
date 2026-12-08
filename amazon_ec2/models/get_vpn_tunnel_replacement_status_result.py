from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .maintenance_details import MaintenanceDetails, MaintenanceDetailsDict


class GetVpnTunnelReplacementStatusResult(SdkBaseModel):
    vpn_connection_id: Optional[str] = Field(default=UNSET, alias="VpnConnectionId")
    """The ID of the Site-to-Site VPN connection."""

    transit_gateway_id: Optional[str] = Field(default=UNSET, alias="TransitGatewayId")
    """The ID of the transit gateway associated with the VPN connection."""

    customer_gateway_id: Optional[str] = Field(default=UNSET, alias="CustomerGatewayId")
    """The ID of the customer gateway."""

    vpn_gateway_id: Optional[str] = Field(default=UNSET, alias="VpnGatewayId")
    """The ID of the virtual private gateway."""

    vpn_tunnel_outside_ip_address: Optional[str] = Field(default=UNSET, alias="VpnTunnelOutsideIpAddress")
    """The external IP address of the VPN tunnel."""

    maintenance_details: Optional[MaintenanceDetails] = Field(default=UNSET, alias="MaintenanceDetails")


class GetVpnTunnelReplacementStatusResultDict(TypedDict):
    vpn_connection_id: NotRequired[str]
    transit_gateway_id: NotRequired[str]
    customer_gateway_id: NotRequired[str]
    vpn_gateway_id: NotRequired[str]
    vpn_tunnel_outside_ip_address: NotRequired[str]
    maintenance_details: NotRequired[MaintenanceDetailsDict]
