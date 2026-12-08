from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.gateway_association_state import GatewayAssociationStateOrStr
from .enums.state_vpn_connection import StateVpnConnectionOrStr
from .enums.type_vpn_connection import TypeVpnConnectionOrStr
from .tag_model import TagModel, TagModelDict
from .vgw_telemetry import VgwTelemetry, VgwTelemetryDict
from .vpn_connection_options_amazon_elastic_compute_cloud_vpn_connection_api import (
    VpnConnectionOptionsAmazonElasticComputeCloudVpnConnectionApi,
    VpnConnectionOptionsAmazonElasticComputeCloudVpnConnectionApiDict,
)
from .vpn_static_route import VpnStaticRoute, VpnStaticRouteDict


class VpnConnectionAmazonElasticComputeCloudVpnConnectionApi(SdkBaseModel):
    category: Optional[str] = Field(default=UNSET, alias="Category")
    """The category of the VPN connection. A value of VPN indicates an Amazon Web Services VPN connection. A value of
    VPN-Classic indicates an Amazon Web Services Classic VPN connection."""

    transit_gateway_id: Optional[str] = Field(default=UNSET, alias="TransitGatewayId")
    """The ID of the transit gateway associated with the VPN connection."""

    vpn_concentrator_id: Optional[str] = Field(default=UNSET, alias="VpnConcentratorId")
    """The ID of the VPN concentrator associated with the VPN connection."""

    core_network_arn: Optional[str] = Field(default=UNSET, alias="CoreNetworkArn")
    """The ARN of the core network."""

    core_network_attachment_arn: Optional[str] = Field(default=UNSET, alias="CoreNetworkAttachmentArn")
    """The ARN of the core network attachment."""

    gateway_association_state: Optional[GatewayAssociationStateOrStr] = Field(
        default=UNSET, alias="GatewayAssociationState"
    )
    """The current state of the gateway association."""

    options: Optional[VpnConnectionOptionsAmazonElasticComputeCloudVpnConnectionApi] = Field(
        default=UNSET, alias="Options"
    )
    routes: Optional[list[VpnStaticRoute]] = Field(default=UNSET, alias="Routes")
    """The static routes associated with the VPN connection."""

    tags: Optional[list[TagModel]] = Field(default=UNSET, alias="Tags")
    """Any tags assigned to the VPN connection."""

    vgw_telemetry: Optional[list[VgwTelemetry]] = Field(default=UNSET, alias="VgwTelemetry")
    """Information about the VPN tunnel."""

    pre_shared_key_arn: Optional[str] = Field(default=UNSET, alias="PreSharedKeyArn")
    """The Amazon Resource Name (ARN) of the Secrets Manager secret storing the pre-shared key(s) for the VPN
    connection."""

    vpn_connection_id: Optional[str] = Field(default=UNSET, alias="VpnConnectionId")
    """The ID of the VPN connection."""

    state: Optional[StateVpnConnectionOrStr] = Field(default=UNSET, alias="State")
    """The current state of the VPN connection."""

    customer_gateway_configuration: Optional[str] = Field(default=UNSET, alias="CustomerGatewayConfiguration")
    """The configuration information for the VPN connection's customer gateway (in the native XML format). This element
    is always present in the CreateVpnConnection response; however, it's present in the DescribeVpnConnections response
    only if the VPN connection is in the pending or available state."""

    type_: Optional[TypeVpnConnectionOrStr] = Field(default=UNSET, alias="Type")
    """The type of VPN connection."""

    customer_gateway_id: Optional[str] = Field(default=UNSET, alias="CustomerGatewayId")
    """The ID of the customer gateway at your end of the VPN connection."""

    vpn_gateway_id: Optional[str] = Field(default=UNSET, alias="VpnGatewayId")
    """The ID of the virtual private gateway at the Amazon Web Services side of the VPN connection."""


class VpnConnectionAmazonElasticComputeCloudVpnConnectionApiDict(TypedDict):
    category: NotRequired[str]
    transit_gateway_id: NotRequired[str]
    vpn_concentrator_id: NotRequired[str]
    core_network_arn: NotRequired[str]
    core_network_attachment_arn: NotRequired[str]
    gateway_association_state: NotRequired[GatewayAssociationStateOrStr]
    options: NotRequired[VpnConnectionOptionsAmazonElasticComputeCloudVpnConnectionApiDict]
    routes: NotRequired[list[VpnStaticRouteDict]]
    tags: NotRequired[list[TagModelDict]]
    vgw_telemetry: NotRequired[list[VgwTelemetryDict]]
    pre_shared_key_arn: NotRequired[str]
    vpn_connection_id: NotRequired[str]
    state: NotRequired[StateVpnConnectionOrStr]
    customer_gateway_configuration: NotRequired[str]
    type_: NotRequired[TypeVpnConnectionOrStr]
    customer_gateway_id: NotRequired[str]
    vpn_gateway_id: NotRequired[str]
