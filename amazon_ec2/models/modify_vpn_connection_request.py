from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ModifyVpnConnectionRequest(SdkBaseModel):
    vpn_connection_id: str = Field(alias="VpnConnectionId")
    """The ID of the VPN connection."""

    transit_gateway_id: Optional[str] = Field(default=UNSET, alias="TransitGatewayId")
    """The ID of the transit gateway."""

    customer_gateway_id: Optional[str] = Field(default=UNSET, alias="CustomerGatewayId")
    """The ID of the customer gateway at your end of the VPN connection."""

    vpn_gateway_id: Optional[str] = Field(default=UNSET, alias="VpnGatewayId")
    """The ID of the virtual private gateway at the Amazon Web Services side of the VPN connection."""

    dry_run: Optional[bool] = Field(default=UNSET, alias="DryRun")
    """Checks whether you have the required permissions for the action, without actually making the request, and
    provides an error response. If you have the required permissions, the error response is DryRunOperation. Otherwise,
    it is UnauthorizedOperation."""


class ModifyVpnConnectionRequestDict(TypedDict):
    vpn_connection_id: str
    transit_gateway_id: NotRequired[str]
    customer_gateway_id: NotRequired[str]
    vpn_gateway_id: NotRequired[str]
    dry_run: NotRequired[bool]
