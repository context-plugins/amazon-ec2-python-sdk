from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .associated_target_network import AssociatedTargetNetwork, AssociatedTargetNetworkDict
from .client_connect_response_options import ClientConnectResponseOptions, ClientConnectResponseOptionsDict
from .client_login_banner_response_options import ClientLoginBannerResponseOptions, ClientLoginBannerResponseOptionsDict
from .client_route_enforcement_response_options import (
    ClientRouteEnforcementResponseOptions,
    ClientRouteEnforcementResponseOptionsDict,
)
from .client_vpn_authentication import ClientVpnAuthentication, ClientVpnAuthenticationDict
from .client_vpn_endpoint_status import ClientVpnEndpointStatus, ClientVpnEndpointStatusDict
from .connection_log_response_options import ConnectionLogResponseOptions, ConnectionLogResponseOptionsDict
from .device_posture_response_options import DevicePostureResponseOptions, DevicePostureResponseOptionsDict
from .enums.endpoint_ip_address_type import EndpointIpAddressTypeOrStr
from .enums.traffic_ip_address_type import TrafficIpAddressTypeOrStr
from .enums.transport_protocol import TransportProtocolOrStr
from .enums.vpn_protocol import VpnProtocolOrStr
from .tag_model import TagModel, TagModelDict
from .transit_gateway_configuration_describe_endpoint_structure import (
    TransitGatewayConfigurationDescribeEndpointStructure,
    TransitGatewayConfigurationDescribeEndpointStructureDict,
)


class ClientVpnEndpoint(SdkBaseModel):
    client_vpn_endpoint_id: Optional[str] = Field(default=UNSET, alias="ClientVpnEndpointId")
    """The ID of the Client VPN endpoint."""

    description: Optional[str] = Field(default=UNSET, alias="Description")
    """A brief description of the endpoint."""

    status: Optional[ClientVpnEndpointStatus] = Field(default=UNSET, alias="Status")
    creation_time: Optional[str] = Field(default=UNSET, alias="CreationTime")
    """The date and time the Client VPN endpoint was created."""

    deletion_time: Optional[str] = Field(default=UNSET, alias="DeletionTime")
    """The date and time the Client VPN endpoint was deleted, if applicable."""

    dns_name: Optional[str] = Field(default=UNSET, alias="DnsName")
    """The DNS name to be used by clients when connecting to the Client VPN endpoint."""

    client_cidr_block: Optional[str] = Field(default=UNSET, alias="ClientCidrBlock")
    """The IPv4 address range, in CIDR notation, from which client IP addresses are assigned."""

    dns_servers: Optional[list[str]] = Field(default=UNSET, alias="DnsServers")
    """Information about the DNS servers to be used for DNS resolution."""

    split_tunnel: Optional[bool] = Field(default=UNSET, alias="SplitTunnel")
    """Indicates whether split-tunnel is enabled in the Client VPN endpoint. For information about split-tunnel VPN
    endpoints, see Split-Tunnel Client VPN endpoint in the Client VPN Administrator Guide."""

    vpn_protocol: Optional[VpnProtocolOrStr] = Field(default=UNSET, alias="VpnProtocol")
    """The protocol used by the VPN session."""

    transport_protocol: Optional[TransportProtocolOrStr] = Field(default=UNSET, alias="TransportProtocol")
    """The transport protocol used by the Client VPN endpoint."""

    vpn_port: Optional[int] = Field(default=UNSET, alias="VpnPort")
    """The port number for the Client VPN endpoint."""

    associated_target_networks: Optional[list[AssociatedTargetNetwork]] = Field(
        default=UNSET, alias="AssociatedTargetNetworks"
    )
    """Information about the associated target networks. A target network is a subnet in a VPC."""

    server_certificate_arn: Optional[str] = Field(default=UNSET, alias="ServerCertificateArn")
    """The ARN of the server certificate."""

    authentication_options: Optional[list[ClientVpnAuthentication]] = Field(
        default=UNSET, alias="AuthenticationOptions"
    )
    """Information about the authentication method used by the Client VPN endpoint."""

    connection_log_options: Optional[ConnectionLogResponseOptions] = Field(default=UNSET, alias="ConnectionLogOptions")
    tags: Optional[list[TagModel]] = Field(default=UNSET, alias="Tags")
    """Any tags assigned to the Client VPN endpoint."""

    security_group_ids: Optional[list[str]] = Field(default=UNSET, alias="SecurityGroupIds")
    """The IDs of the security groups for the target network."""

    vpc_id: Optional[str] = Field(default=UNSET, alias="VpcId")
    """The ID of the VPC."""

    self_service_portal_url: Optional[str] = Field(default=UNSET, alias="SelfServicePortalUrl")
    """The URL of the self-service portal."""

    client_connect_options: Optional[ClientConnectResponseOptions] = Field(default=UNSET, alias="ClientConnectOptions")
    session_timeout_hours: Optional[int] = Field(default=UNSET, alias="SessionTimeoutHours")
    """The maximum VPN session duration time in hours. Valid values: 8 | 10 | 12 | 24 Default value: 24"""

    client_login_banner_options: Optional[ClientLoginBannerResponseOptions] = Field(
        default=UNSET, alias="ClientLoginBannerOptions"
    )
    client_route_enforcement_options: Optional[ClientRouteEnforcementResponseOptions] = Field(
        default=UNSET, alias="ClientRouteEnforcementOptions"
    )
    disconnect_on_session_timeout: Optional[bool] = Field(default=UNSET, alias="DisconnectOnSessionTimeout")
    """Indicates whether the client VPN session is disconnected after the maximum sessionTimeoutHours is reached. If
    true, users are prompted to reconnect client VPN. If false, client VPN attempts to reconnect automatically. The
    default value is true."""

    endpoint_ip_address_type: Optional[EndpointIpAddressTypeOrStr] = Field(default=UNSET, alias="EndpointIpAddressType")
    """The IP address type of the Client VPN endpoint. Possible values are ipv4 for IPv4 addressing only, ipv6 for IPv6
    addressing only, or dual-stack for both IPv4 and IPv6 addressing."""

    traffic_ip_address_type: Optional[TrafficIpAddressTypeOrStr] = Field(default=UNSET, alias="TrafficIpAddressType")
    """The IP address type of the Client VPN endpoint. Possible values are either ipv4 for IPv4 addressing only, ipv6
    for IPv6 addressing only, or dual-stack for both IPv4 and IPv6 addressing."""

    transit_gateway_configuration: Optional[TransitGatewayConfigurationDescribeEndpointStructure] = Field(
        default=UNSET, alias="TransitGatewayConfiguration"
    )
    device_posture_options: Optional[DevicePostureResponseOptions] = Field(default=UNSET, alias="DevicePostureOptions")


class ClientVpnEndpointDict(TypedDict):
    client_vpn_endpoint_id: NotRequired[str]
    description: NotRequired[str]
    status: NotRequired[ClientVpnEndpointStatusDict]
    creation_time: NotRequired[str]
    deletion_time: NotRequired[str]
    dns_name: NotRequired[str]
    client_cidr_block: NotRequired[str]
    dns_servers: NotRequired[list[str]]
    split_tunnel: NotRequired[bool]
    vpn_protocol: NotRequired[VpnProtocolOrStr]
    transport_protocol: NotRequired[TransportProtocolOrStr]
    vpn_port: NotRequired[int]
    associated_target_networks: NotRequired[list[AssociatedTargetNetworkDict]]
    server_certificate_arn: NotRequired[str]
    authentication_options: NotRequired[list[ClientVpnAuthenticationDict]]
    connection_log_options: NotRequired[ConnectionLogResponseOptionsDict]
    tags: NotRequired[list[TagModelDict]]
    security_group_ids: NotRequired[list[str]]
    vpc_id: NotRequired[str]
    self_service_portal_url: NotRequired[str]
    client_connect_options: NotRequired[ClientConnectResponseOptionsDict]
    session_timeout_hours: NotRequired[int]
    client_login_banner_options: NotRequired[ClientLoginBannerResponseOptionsDict]
    client_route_enforcement_options: NotRequired[ClientRouteEnforcementResponseOptionsDict]
    disconnect_on_session_timeout: NotRequired[bool]
    endpoint_ip_address_type: NotRequired[EndpointIpAddressTypeOrStr]
    traffic_ip_address_type: NotRequired[TrafficIpAddressTypeOrStr]
    transit_gateway_configuration: NotRequired[TransitGatewayConfigurationDescribeEndpointStructureDict]
    device_posture_options: NotRequired[DevicePostureResponseOptionsDict]
