from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .client_connect_options import ClientConnectOptions, ClientConnectOptionsDict
from .client_login_banner_options import ClientLoginBannerOptions, ClientLoginBannerOptionsDict
from .client_route_enforcement_options import ClientRouteEnforcementOptions, ClientRouteEnforcementOptionsDict
from .client_vpn_authentication_request import ClientVpnAuthenticationRequest, ClientVpnAuthenticationRequestDict
from .connection_log_options import ConnectionLogOptions, ConnectionLogOptionsDict
from .device_posture_options import DevicePostureOptions, DevicePostureOptionsDict
from .enums.endpoint_ip_address_type_variant_crqell import EndpointIpAddressTypeVariantCrqellOrStr
from .enums.self_service_portal import SelfServicePortalOrStr
from .enums.traffic_ip_address_type_variant_ncrhjm import TrafficIpAddressTypeVariantNcrhjmOrStr
from .enums.transport_protocol_variant_ysdnvu import TransportProtocolVariantYsdnvuOrStr
from .tag_specification import TagSpecification, TagSpecificationDict
from .transit_gateway_configuration_input_structure import (
    TransitGatewayConfigurationInputStructure,
    TransitGatewayConfigurationInputStructureDict,
)


class ActionCreateClientVpnEndpointRequest(SdkBaseModel):
    action: Literal["CreateClientVpnEndpoint"] = Field(default="CreateClientVpnEndpoint", alias="Action")
    version: Literal["2016-11-15"] = Field(default="2016-11-15", alias="Version")
    client_cidr_block: Optional[str] = Field(default=UNSET, alias="ClientCidrBlock")
    """The IPv4 address range, in CIDR notation, from which to assign client IP addresses. The address range cannot
    overlap with the local CIDR of the VPC in which the associated subnet is located, or the routes that you add
    manually. The address range cannot be changed after the Client VPN endpoint has been created. Client CIDR range must
    have a size of at least /22 and must not be greater than /12."""

    server_certificate_arn: str = Field(alias="ServerCertificateArn")
    """The ARN of the server certificate. For more information, see the Certificate Manager User Guide."""

    authentication_options: list[ClientVpnAuthenticationRequest] = Field(alias="AuthenticationOptions")
    """Information about the authentication method to be used to authenticate clients."""

    connection_log_options: ConnectionLogOptions = Field(alias="ConnectionLogOptions")
    dns_servers: Optional[list[str]] = Field(default=UNSET, alias="DnsServers")
    """Information about the DNS servers to be used for DNS resolution. A Client VPN endpoint can have up to two DNS
    servers. If no DNS server is specified, the DNS address configured on the device is used for the DNS server."""

    transport_protocol: Optional[TransportProtocolVariantYsdnvuOrStr] = Field(default=UNSET, alias="TransportProtocol")
    """The transport protocol to be used by the VPN session. Default value: udp"""

    vpn_port: Optional[int] = Field(default=UNSET, alias="VpnPort")
    """The port number to assign to the Client VPN endpoint for TCP and UDP traffic. Valid Values: 443 | 1194 Default
    Value: 443"""

    description: Optional[str] = Field(default=UNSET, alias="Description")
    """A brief description of the Client VPN endpoint."""

    split_tunnel: Optional[bool] = Field(default=UNSET, alias="SplitTunnel")
    """Indicates whether split-tunnel is enabled on the Client VPN endpoint. By default, split-tunnel on a VPN endpoint
    is disabled. For information about split-tunnel VPN endpoints, see Split-tunnel Client VPN endpoint in the Client
    VPN Administrator Guide."""

    dry_run: Optional[bool] = Field(default=UNSET, alias="DryRun")
    """Checks whether you have the required permissions for the action, without actually making the request, and
    provides an error response. If you have the required permissions, the error response is DryRunOperation. Otherwise,
    it is UnauthorizedOperation."""

    client_token: Optional[str] = Field(default=UNSET, alias="ClientToken")
    """Unique, case-sensitive identifier that you provide to ensure the idempotency of the request. For more
    information, see Ensuring idempotency."""

    tag_specifications: Optional[list[TagSpecification]] = Field(default=UNSET, alias="TagSpecifications")
    """The tags to apply to the Client VPN endpoint during creation."""

    security_group_ids: Optional[list[str]] = Field(default=UNSET, alias="SecurityGroupIds")
    """The IDs of one or more security groups to apply to the target network. You must also specify the ID of the VPC
    that contains the security groups."""

    vpc_id: Optional[str] = Field(default=UNSET, alias="VpcId")
    """The ID of the VPC to associate with the Client VPN endpoint. If no security group IDs are specified in the
    request, the default security group for the VPC is applied."""

    self_service_portal: Optional[SelfServicePortalOrStr] = Field(default=UNSET, alias="SelfServicePortal")
    """Specify whether to enable the self-service portal for the Client VPN endpoint. Default Value: enabled"""

    client_connect_options: Optional[ClientConnectOptions] = Field(default=UNSET, alias="ClientConnectOptions")
    session_timeout_hours: Optional[int] = Field(default=UNSET, alias="SessionTimeoutHours")
    """The maximum VPN session duration time in hours. Valid values: 8 | 10 | 12 | 24 Default value: 24"""

    client_login_banner_options: Optional[ClientLoginBannerOptions] = Field(
        default=UNSET, alias="ClientLoginBannerOptions"
    )
    client_route_enforcement_options: Optional[ClientRouteEnforcementOptions] = Field(
        default=UNSET, alias="ClientRouteEnforcementOptions"
    )
    disconnect_on_session_timeout: Optional[bool] = Field(default=UNSET, alias="DisconnectOnSessionTimeout")
    """Indicates whether the client VPN session is disconnected after the maximum timeout specified in
    SessionTimeoutHours is reached. If true, users are prompted to reconnect client VPN. If false, client VPN attempts
    to reconnect automatically. The default value is true."""

    endpoint_ip_address_type: Optional[EndpointIpAddressTypeVariantCrqellOrStr] = Field(
        default=UNSET, alias="EndpointIpAddressType"
    )
    """The IP address type for the Client VPN endpoint. Valid values are ipv4 (default) for IPv4 addressing only, ipv6
    for IPv6 addressing only, or dual-stack for both IPv4 and IPv6 addressing. When set to dual-stack, clients can
    connect to the endpoint using either IPv4 or IPv6 addresses.."""

    traffic_ip_address_type: Optional[TrafficIpAddressTypeVariantNcrhjmOrStr] = Field(
        default=UNSET, alias="TrafficIpAddressType"
    )
    """The IP address type for traffic within the Client VPN tunnel. Valid values are ipv4 (default) for IPv4 traffic
    only, ipv6 for IPv6 addressing only, or dual-stack for both IPv4 and IPv6 traffic. When set to dual-stack, clients
    can access both IPv4 and IPv6 resources through the VPN ."""

    transit_gateway_configuration: Optional[TransitGatewayConfigurationInputStructure] = Field(
        default=UNSET, alias="TransitGatewayConfiguration"
    )
    device_posture_options: Optional[DevicePostureOptions] = Field(default=UNSET, alias="DevicePostureOptions")


class ActionCreateClientVpnEndpointRequestDict(TypedDict):
    action: Literal["CreateClientVpnEndpoint"]
    version: Literal["2016-11-15"]
    client_cidr_block: NotRequired[str]
    server_certificate_arn: str
    authentication_options: list[ClientVpnAuthenticationRequestDict]
    connection_log_options: ConnectionLogOptionsDict
    dns_servers: NotRequired[list[str]]
    transport_protocol: NotRequired[TransportProtocolVariantYsdnvuOrStr]
    vpn_port: NotRequired[int]
    description: NotRequired[str]
    split_tunnel: NotRequired[bool]
    dry_run: NotRequired[bool]
    client_token: NotRequired[str]
    tag_specifications: NotRequired[list[TagSpecificationDict]]
    security_group_ids: NotRequired[list[str]]
    vpc_id: NotRequired[str]
    self_service_portal: NotRequired[SelfServicePortalOrStr]
    client_connect_options: NotRequired[ClientConnectOptionsDict]
    session_timeout_hours: NotRequired[int]
    client_login_banner_options: NotRequired[ClientLoginBannerOptionsDict]
    client_route_enforcement_options: NotRequired[ClientRouteEnforcementOptionsDict]
    disconnect_on_session_timeout: NotRequired[bool]
    endpoint_ip_address_type: NotRequired[EndpointIpAddressTypeVariantCrqellOrStr]
    traffic_ip_address_type: NotRequired[TrafficIpAddressTypeVariantNcrhjmOrStr]
    transit_gateway_configuration: NotRequired[TransitGatewayConfigurationInputStructureDict]
    device_posture_options: NotRequired[DevicePostureOptionsDict]
