from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.tunnel_bandwidth_vpn_connection_options import TunnelBandwidthVpnConnectionOptionsOrStr
from .enums.tunnel_inside_ip_version_vpn_connection_options import TunnelInsideIpVersionVpnConnectionOptionsOrStr
from .tunnel_option import TunnelOption, TunnelOptionDict


class VpnConnectionOptionsAmazonElasticComputeCloudVpnConnectionApi(SdkBaseModel):
    enable_acceleration: Optional[bool] = Field(default=UNSET, alias="EnableAcceleration")
    """Indicates whether acceleration is enabled for the VPN connection."""

    static_routes_only: Optional[bool] = Field(default=UNSET, alias="StaticRoutesOnly")
    """Indicates whether the VPN connection uses static routes only. Static routes must be used for devices that don't
    support BGP."""

    local_ipv4_network_cidr: Optional[str] = Field(default=UNSET, alias="LocalIpv4NetworkCidr")
    """The IPv4 CIDR on the customer gateway (on-premises) side of the VPN connection."""

    remote_ipv4_network_cidr: Optional[str] = Field(default=UNSET, alias="RemoteIpv4NetworkCidr")
    """The IPv4 CIDR on the Amazon Web Services side of the VPN connection."""

    local_ipv6_network_cidr: Optional[str] = Field(default=UNSET, alias="LocalIpv6NetworkCidr")
    """The IPv6 CIDR on the customer gateway (on-premises) side of the VPN connection."""

    remote_ipv6_network_cidr: Optional[str] = Field(default=UNSET, alias="RemoteIpv6NetworkCidr")
    """The IPv6 CIDR on the Amazon Web Services side of the VPN connection."""

    outside_ip_address_type: Optional[str] = Field(default=UNSET, alias="OutsideIpAddressType")
    """The type of IPv4 address assigned to the outside interface of the customer gateway. Valid values: PrivateIpv4 |
    PublicIpv4 | Ipv6 Default: PublicIpv4"""

    transport_transit_gateway_attachment_id: Optional[str] = Field(
        default=UNSET, alias="TransportTransitGatewayAttachmentId"
    )
    """The transit gateway attachment ID in use for the VPN tunnel."""

    tunnel_inside_ip_version: Optional[TunnelInsideIpVersionVpnConnectionOptionsOrStr] = Field(
        default=UNSET, alias="TunnelInsideIpVersion"
    )
    """Indicates whether the VPN tunnels process IPv4 or IPv6 traffic."""

    tunnel_options: Optional[list[TunnelOption]] = Field(default=UNSET, alias="TunnelOptions")
    """Indicates the VPN tunnel options."""

    tunnel_bandwidth: Optional[TunnelBandwidthVpnConnectionOptionsOrStr] = Field(default=UNSET, alias="TunnelBandwidth")
    """The configured bandwidth for the VPN tunnel. Represents the current throughput capacity setting for the tunnel
    connection. standard tunnel bandwidth supports up to 1.25 Gbps per tunnel while large supports up to 5 Gbps per
    tunnel. If no tunnel bandwidth was specified for the connection, standard is used as the default value."""


class VpnConnectionOptionsAmazonElasticComputeCloudVpnConnectionApiDict(TypedDict):
    enable_acceleration: NotRequired[bool]
    static_routes_only: NotRequired[bool]
    local_ipv4_network_cidr: NotRequired[str]
    remote_ipv4_network_cidr: NotRequired[str]
    local_ipv6_network_cidr: NotRequired[str]
    remote_ipv6_network_cidr: NotRequired[str]
    outside_ip_address_type: NotRequired[str]
    transport_transit_gateway_attachment_id: NotRequired[str]
    tunnel_inside_ip_version: NotRequired[TunnelInsideIpVersionVpnConnectionOptionsOrStr]
    tunnel_options: NotRequired[list[TunnelOptionDict]]
    tunnel_bandwidth: NotRequired[TunnelBandwidthVpnConnectionOptionsOrStr]
