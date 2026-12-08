from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.tunnel_bandwidth_amazon_elastic_compute_cloud_vpn_connection_api import (
    TunnelBandwidthAmazonElasticComputeCloudVpnConnectionApiOrStr,
)
from .enums.tunnel_inside_ip_version_amazon_elastic_compute_cloud_vpn_connection_api import (
    TunnelInsideIpVersionAmazonElasticComputeCloudVpnConnectionApiOrStr,
)
from .vpn_tunnel_options_specification import VpnTunnelOptionsSpecification, VpnTunnelOptionsSpecificationDict


class VpnConnectionOptionsSpecification(SdkBaseModel):
    enable_acceleration: Optional[bool] = Field(default=UNSET, alias="EnableAcceleration")
    """Indicate whether to enable acceleration for the VPN connection. Default: false"""

    tunnel_inside_ip_version: Optional[TunnelInsideIpVersionAmazonElasticComputeCloudVpnConnectionApiOrStr] = Field(
        default=UNSET, alias="TunnelInsideIpVersion"
    )
    """Indicate whether the VPN tunnels process IPv4 or IPv6 traffic. Default: ipv4"""

    tunnel_options: Optional[list[VpnTunnelOptionsSpecification]] = Field(default=UNSET, alias="TunnelOptions")
    """The tunnel options for the VPN connection."""

    local_ipv4_network_cidr: Optional[str] = Field(default=UNSET, alias="LocalIpv4NetworkCidr")
    """The IPv4 CIDR on the customer gateway (on-premises) side of the VPN connection. Default: 0.0.0.0/0"""

    remote_ipv4_network_cidr: Optional[str] = Field(default=UNSET, alias="RemoteIpv4NetworkCidr")
    """The IPv4 CIDR on the Amazon Web Services side of the VPN connection. Default: 0.0.0.0/0"""

    local_ipv6_network_cidr: Optional[str] = Field(default=UNSET, alias="LocalIpv6NetworkCidr")
    """The IPv6 CIDR on the customer gateway (on-premises) side of the VPN connection. Default: ::/0"""

    remote_ipv6_network_cidr: Optional[str] = Field(default=UNSET, alias="RemoteIpv6NetworkCidr")
    """The IPv6 CIDR on the Amazon Web Services side of the VPN connection. Default: ::/0"""

    outside_ip_address_type: Optional[str] = Field(default=UNSET, alias="OutsideIpAddressType")
    """The type of IP address assigned to the outside interface of the customer gateway device. Valid values:
    PrivateIpv4 | PublicIpv4 | Ipv6 Default: PublicIpv4"""

    transport_transit_gateway_attachment_id: Optional[str] = Field(
        default=UNSET, alias="TransportTransitGatewayAttachmentId"
    )
    """The transit gateway attachment ID to use for the VPN tunnel. Required if OutsideIpAddressType is set to
    PrivateIpv4."""

    tunnel_bandwidth: Optional[TunnelBandwidthAmazonElasticComputeCloudVpnConnectionApiOrStr] = Field(
        default=UNSET, alias="TunnelBandwidth"
    )
    """The desired bandwidth specification for the VPN tunnel, used when creating or modifying VPN connection options to
    set the tunnel's throughput capacity. standard supports up to 1.25 Gbps per tunnel, while large supports up to 5
    Gbps per tunnel. The default value is standard. Existing VPN connections without a bandwidth setting will
    automatically default to standard."""

    static_routes_only: Optional[bool] = Field(default=UNSET, alias="StaticRoutesOnly")
    """Indicate whether the VPN connection uses static routes only. If you are creating a VPN connection for a device
    that does not support BGP, you must specify true. Use CreateVpnConnectionRoute to create a static route. Default:
    false"""


class VpnConnectionOptionsSpecificationDict(TypedDict):
    enable_acceleration: NotRequired[bool]
    tunnel_inside_ip_version: NotRequired[TunnelInsideIpVersionAmazonElasticComputeCloudVpnConnectionApiOrStr]
    tunnel_options: NotRequired[list[VpnTunnelOptionsSpecificationDict]]
    local_ipv4_network_cidr: NotRequired[str]
    remote_ipv4_network_cidr: NotRequired[str]
    local_ipv6_network_cidr: NotRequired[str]
    remote_ipv6_network_cidr: NotRequired[str]
    outside_ip_address_type: NotRequired[str]
    transport_transit_gateway_attachment_id: NotRequired[str]
    tunnel_bandwidth: NotRequired[TunnelBandwidthAmazonElasticComputeCloudVpnConnectionApiOrStr]
    static_routes_only: NotRequired[bool]
