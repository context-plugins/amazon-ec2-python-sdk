from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class GetActiveVpnTunnelStatusRequest(SdkBaseModel):
    vpn_connection_id: str = Field(alias="VpnConnectionId")
    """The ID of the VPN connection for which to retrieve the active tunnel status."""

    vpn_tunnel_outside_ip_address: str = Field(alias="VpnTunnelOutsideIpAddress")
    """The external IP address of the VPN tunnel for which to retrieve the active status."""

    dry_run: Optional[bool] = Field(default=UNSET, alias="DryRun")
    """Checks whether you have the required permissions for the action, without actually making the request."""


class GetActiveVpnTunnelStatusRequestDict(TypedDict):
    vpn_connection_id: str
    vpn_tunnel_outside_ip_address: str
    dry_run: NotRequired[bool]
