from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ActionGetActiveVpnTunnelStatusRequest(SdkBaseModel):
    action: Literal["GetActiveVpnTunnelStatus"] = Field(default="GetActiveVpnTunnelStatus", alias="Action")
    version: Literal["2016-11-15"] = Field(default="2016-11-15", alias="Version")
    vpn_connection_id: str = Field(alias="VpnConnectionId")
    """The ID of the VPN connection for which to retrieve the active tunnel status."""

    vpn_tunnel_outside_ip_address: str = Field(alias="VpnTunnelOutsideIpAddress")
    """The external IP address of the VPN tunnel for which to retrieve the active status."""

    dry_run: Optional[bool] = Field(default=UNSET, alias="DryRun")
    """Checks whether you have the required permissions for the action, without actually making the request."""


class ActionGetActiveVpnTunnelStatusRequestDict(TypedDict):
    action: Literal["GetActiveVpnTunnelStatus"]
    version: Literal["2016-11-15"]
    vpn_connection_id: str
    vpn_tunnel_outside_ip_address: str
    dry_run: NotRequired[bool]
