from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ActionModifyVpnTunnelCertificateRequest(SdkBaseModel):
    action: Literal["ModifyVpnTunnelCertificate"] = Field(default="ModifyVpnTunnelCertificate", alias="Action")
    version: Literal["2016-11-15"] = Field(default="2016-11-15", alias="Version")
    vpn_connection_id: str = Field(alias="VpnConnectionId")
    """The ID of the Amazon Web Services Site-to-Site VPN connection."""

    vpn_tunnel_outside_ip_address: str = Field(alias="VpnTunnelOutsideIpAddress")
    """The external IP address of the VPN tunnel."""

    dry_run: Optional[bool] = Field(default=UNSET, alias="DryRun")
    """Checks whether you have the required permissions for the action, without actually making the request, and
    provides an error response. If you have the required permissions, the error response is DryRunOperation. Otherwise,
    it is UnauthorizedOperation."""


class ActionModifyVpnTunnelCertificateRequestDict(TypedDict):
    action: Literal["ModifyVpnTunnelCertificate"]
    version: Literal["2016-11-15"]
    vpn_connection_id: str
    vpn_tunnel_outside_ip_address: str
    dry_run: NotRequired[bool]
