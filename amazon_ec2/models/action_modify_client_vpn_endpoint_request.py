from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .client_connect_options import ClientConnectOptions, ClientConnectOptionsDict
from .client_login_banner_options import ClientLoginBannerOptions, ClientLoginBannerOptionsDict
from .client_route_enforcement_options import ClientRouteEnforcementOptions, ClientRouteEnforcementOptionsDict
from .connection_log_options import ConnectionLogOptions, ConnectionLogOptionsDict
from .device_posture_options import DevicePostureOptions, DevicePostureOptionsDict
from .dns_servers_options_modify_structure import DnsServersOptionsModifyStructure, DnsServersOptionsModifyStructureDict
from .enums.self_service_portal_variant_qfajct import SelfServicePortalVariantQfajctOrStr
from .transit_gateway_configuration_input_structure import (
    TransitGatewayConfigurationInputStructure,
    TransitGatewayConfigurationInputStructureDict,
)


class ActionModifyClientVpnEndpointRequest(SdkBaseModel):
    action: Literal["ModifyClientVpnEndpoint"] = Field(default="ModifyClientVpnEndpoint", alias="Action")
    version: Literal["2016-11-15"] = Field(default="2016-11-15", alias="Version")
    client_vpn_endpoint_id: str = Field(alias="ClientVpnEndpointId")
    """The ID of the Client VPN endpoint to modify."""

    server_certificate_arn: Optional[str] = Field(default=UNSET, alias="ServerCertificateArn")
    """The ARN of the server certificate to be used. The server certificate must be provisioned in Certificate Manager
    (ACM)."""

    connection_log_options: Optional[ConnectionLogOptions] = Field(default=UNSET, alias="ConnectionLogOptions")
    dns_servers: Optional[DnsServersOptionsModifyStructure] = Field(default=UNSET, alias="DnsServers")
    vpn_port: Optional[int] = Field(default=UNSET, alias="VpnPort")
    """The port number to assign to the Client VPN endpoint for TCP and UDP traffic. Valid Values: 443 | 1194 Default
    Value: 443"""

    description: Optional[str] = Field(default=UNSET, alias="Description")
    """A brief description of the Client VPN endpoint."""

    split_tunnel: Optional[bool] = Field(default=UNSET, alias="SplitTunnel")
    """Indicates whether the VPN is split-tunnel. For information about split-tunnel VPN endpoints, see Split-tunnel
    Client VPN endpoint in the Client VPN Administrator Guide."""

    dry_run: Optional[bool] = Field(default=UNSET, alias="DryRun")
    """Checks whether you have the required permissions for the action, without actually making the request, and
    provides an error response. If you have the required permissions, the error response is DryRunOperation. Otherwise,
    it is UnauthorizedOperation."""

    security_group_ids: Optional[list[str]] = Field(default=UNSET, alias="SecurityGroupIds")
    """The IDs of one or more security groups to apply to the target network."""

    vpc_id: Optional[str] = Field(default=UNSET, alias="VpcId")
    """The ID of the VPC to associate with the Client VPN endpoint."""

    self_service_portal: Optional[SelfServicePortalVariantQfajctOrStr] = Field(default=UNSET, alias="SelfServicePortal")
    """Specify whether to enable the self-service portal for the Client VPN endpoint."""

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
    sessionTimeoutHours is reached. If true, users are prompted to reconnect client VPN. If false, client VPN attempts
    to reconnect automatically. The default value is true."""

    transit_gateway_configuration: Optional[TransitGatewayConfigurationInputStructure] = Field(
        default=UNSET, alias="TransitGatewayConfiguration"
    )
    device_posture_options: Optional[DevicePostureOptions] = Field(default=UNSET, alias="DevicePostureOptions")


class ActionModifyClientVpnEndpointRequestDict(TypedDict):
    action: Literal["ModifyClientVpnEndpoint"]
    version: Literal["2016-11-15"]
    client_vpn_endpoint_id: str
    server_certificate_arn: NotRequired[str]
    connection_log_options: NotRequired[ConnectionLogOptionsDict]
    dns_servers: NotRequired[DnsServersOptionsModifyStructureDict]
    vpn_port: NotRequired[int]
    description: NotRequired[str]
    split_tunnel: NotRequired[bool]
    dry_run: NotRequired[bool]
    security_group_ids: NotRequired[list[str]]
    vpc_id: NotRequired[str]
    self_service_portal: NotRequired[SelfServicePortalVariantQfajctOrStr]
    client_connect_options: NotRequired[ClientConnectOptionsDict]
    session_timeout_hours: NotRequired[int]
    client_login_banner_options: NotRequired[ClientLoginBannerOptionsDict]
    client_route_enforcement_options: NotRequired[ClientRouteEnforcementOptionsDict]
    disconnect_on_session_timeout: NotRequired[bool]
    transit_gateway_configuration: NotRequired[TransitGatewayConfigurationInputStructureDict]
    device_posture_options: NotRequired[DevicePostureOptionsDict]
