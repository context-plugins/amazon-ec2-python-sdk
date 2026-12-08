from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ReplaceVpnTunnelRequest(SdkBaseModel):
    vpn_connection_id: str = Field(alias="VpnConnectionId")
    """The ID of the Site-to-Site VPN connection."""

    vpn_tunnel_outside_ip_address: str = Field(alias="VpnTunnelOutsideIpAddress")
    """The external IP address of the VPN tunnel."""

    apply_pending_maintenance: Optional[bool] = Field(default=UNSET, alias="ApplyPendingMaintenance")
    """Trigger pending tunnel endpoint maintenance."""

    dry_run: Optional[bool] = Field(default=UNSET, alias="DryRun")
    """Checks whether you have the required permissions for the action, without actually making the request, and
    provides an error response. If you have the required permissions, the error response is DryRunOperation. Otherwise,
    it is UnauthorizedOperation."""


class ReplaceVpnTunnelRequestDict(TypedDict):
    vpn_connection_id: str
    vpn_tunnel_outside_ip_address: str
    apply_pending_maintenance: NotRequired[bool]
    dry_run: NotRequired[bool]
