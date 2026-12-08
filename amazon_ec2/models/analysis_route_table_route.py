from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class AnalysisRouteTableRoute(SdkBaseModel):
    destination_cidr: Optional[str] = Field(default=UNSET, alias="DestinationCidr")
    """The destination IPv4 address, in CIDR notation."""

    destination_prefix_list_id: Optional[str] = Field(default=UNSET, alias="DestinationPrefixListId")
    """The prefix of the Amazon Web Services service."""

    egress_only_internet_gateway_id: Optional[str] = Field(default=UNSET, alias="EgressOnlyInternetGatewayId")
    """The ID of an egress-only internet gateway."""

    gateway_id: Optional[str] = Field(default=UNSET, alias="GatewayId")
    """The ID of the gateway, such as an internet gateway or virtual private gateway."""

    instance_id: Optional[str] = Field(default=UNSET, alias="InstanceId")
    """The ID of the instance, such as a NAT instance."""

    nat_gateway_id: Optional[str] = Field(default=UNSET, alias="NatGatewayId")
    """The ID of a NAT gateway."""

    network_interface_id: Optional[str] = Field(default=UNSET, alias="NetworkInterfaceId")
    """The ID of a network interface."""

    origin: Optional[str] = Field(default=UNSET, alias="Origin")
    """Describes how the route was created. The following are the possible values: CreateRouteTable - The route was
    automatically created when the route table was created. CreateRoute - The route was manually added to the route
    table. EnableVgwRoutePropagation - The route was propagated by route propagation."""

    transit_gateway_id: Optional[str] = Field(default=UNSET, alias="TransitGatewayId")
    """The ID of a transit gateway."""

    vpc_peering_connection_id: Optional[str] = Field(default=UNSET, alias="VpcPeeringConnectionId")
    """The ID of a VPC peering connection."""

    state: Optional[str] = Field(default=UNSET, alias="State")
    """The state. The following are the possible values: active blackhole"""

    carrier_gateway_id: Optional[str] = Field(default=UNSET, alias="CarrierGatewayId")
    """The ID of a carrier gateway."""

    core_network_arn: Optional[str] = Field(default=UNSET, alias="CoreNetworkArn")
    """The Amazon Resource Name (ARN) of a core network."""

    local_gateway_id: Optional[str] = Field(default=UNSET, alias="LocalGatewayId")
    """The ID of a local gateway."""


class AnalysisRouteTableRouteDict(TypedDict):
    destination_cidr: NotRequired[str]
    destination_prefix_list_id: NotRequired[str]
    egress_only_internet_gateway_id: NotRequired[str]
    gateway_id: NotRequired[str]
    instance_id: NotRequired[str]
    nat_gateway_id: NotRequired[str]
    network_interface_id: NotRequired[str]
    origin: NotRequired[str]
    transit_gateway_id: NotRequired[str]
    vpc_peering_connection_id: NotRequired[str]
    state: NotRequired[str]
    carrier_gateway_id: NotRequired[str]
    core_network_arn: NotRequired[str]
    local_gateway_id: NotRequired[str]
