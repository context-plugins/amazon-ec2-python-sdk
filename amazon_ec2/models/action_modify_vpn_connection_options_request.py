from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.tunnel_bandwidth import TunnelBandwidthOrStr


class ActionModifyVpnConnectionOptionsRequest(SdkBaseModel):
    action: Literal["ModifyVpnConnectionOptions"] = Field(default="ModifyVpnConnectionOptions", alias="Action")
    version: Literal["2016-11-15"] = Field(default="2016-11-15", alias="Version")
    vpn_connection_id: str = Field(alias="VpnConnectionId")
    """The ID of the Site-to-Site VPN connection."""

    local_ipv4_network_cidr: Optional[str] = Field(default=UNSET, alias="LocalIpv4NetworkCidr")
    """The IPv4 CIDR on the customer gateway (on-premises) side of the VPN connection. Default: 0.0.0.0/0"""

    remote_ipv4_network_cidr: Optional[str] = Field(default=UNSET, alias="RemoteIpv4NetworkCidr")
    """The IPv4 CIDR on the Amazon Web Services side of the VPN connection. Default: 0.0.0.0/0"""

    local_ipv6_network_cidr: Optional[str] = Field(default=UNSET, alias="LocalIpv6NetworkCidr")
    """The IPv6 CIDR on the customer gateway (on-premises) side of the VPN connection. Default: ::/0"""

    remote_ipv6_network_cidr: Optional[str] = Field(default=UNSET, alias="RemoteIpv6NetworkCidr")
    """The IPv6 CIDR on the Amazon Web Services side of the VPN connection. Default: ::/0"""

    tunnel_bandwidth: Optional[TunnelBandwidthOrStr] = Field(default=UNSET, alias="TunnelBandwidth")
    """The desired bandwidth specification for the VPN connection. standard supports up to 1.25 Gbps per tunnel, while
    large supports up to 5 Gbps per tunnel. Large bandwidth is only available for VPN connections attached to a transit
    gateway or to Cloud WAN. The default value is standard."""

    dry_run: Optional[bool] = Field(default=UNSET, alias="DryRun")
    """Checks whether you have the required permissions for the action, without actually making the request, and
    provides an error response. If you have the required permissions, the error response is DryRunOperation. Otherwise,
    it is UnauthorizedOperation."""


class ActionModifyVpnConnectionOptionsRequestDict(TypedDict):
    action: Literal["ModifyVpnConnectionOptions"]
    version: Literal["2016-11-15"]
    vpn_connection_id: str
    local_ipv4_network_cidr: NotRequired[str]
    remote_ipv4_network_cidr: NotRequired[str]
    local_ipv6_network_cidr: NotRequired[str]
    remote_ipv6_network_cidr: NotRequired[str]
    tunnel_bandwidth: NotRequired[TunnelBandwidthOrStr]
    dry_run: NotRequired[bool]
