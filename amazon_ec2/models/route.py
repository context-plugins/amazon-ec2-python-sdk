from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.origin import OriginOrStr
from .enums.state_route import StateRouteOrStr


class Route(SdkBaseModel):
    destination_cidr_block: Optional[str] = Field(default=UNSET, alias="DestinationCidrBlock")
    """The IPv4 CIDR block used for the destination match."""

    destination_ipv6_cidr_block: Optional[str] = Field(default=UNSET, alias="DestinationIpv6CidrBlock")
    """The IPv6 CIDR block used for the destination match."""

    destination_prefix_list_id: Optional[str] = Field(default=UNSET, alias="DestinationPrefixListId")
    """The prefix of the Amazon Web Services service."""

    egress_only_internet_gateway_id: Optional[str] = Field(default=UNSET, alias="EgressOnlyInternetGatewayId")
    """The ID of the egress-only internet gateway."""

    gateway_id: Optional[str] = Field(default=UNSET, alias="GatewayId")
    """The ID of a gateway attached to your VPC."""

    instance_id: Optional[str] = Field(default=UNSET, alias="InstanceId")
    """The ID of a NAT instance in your VPC."""

    instance_owner_id: Optional[str] = Field(default=UNSET, alias="InstanceOwnerId")
    """The ID of Amazon Web Services account that owns the instance."""

    nat_gateway_id: Optional[str] = Field(default=UNSET, alias="NatGatewayId")
    """The ID of a NAT gateway."""

    transit_gateway_id: Optional[str] = Field(default=UNSET, alias="TransitGatewayId")
    """The ID of a transit gateway."""

    local_gateway_id: Optional[str] = Field(default=UNSET, alias="LocalGatewayId")
    """The ID of the local gateway."""

    carrier_gateway_id: Optional[str] = Field(default=UNSET, alias="CarrierGatewayId")
    """The ID of the carrier gateway."""

    network_interface_id: Optional[str] = Field(default=UNSET, alias="NetworkInterfaceId")
    """The ID of the network interface."""

    origin: Optional[OriginOrStr] = Field(default=UNSET, alias="Origin")
    """Describes how the route was created. CreateRouteTable - The route was automatically created when the route table
    was created. CreateRoute - The route was manually added to the route table. EnableVgwRoutePropagation - The route
    was propagated by route propagation. Advertisement - The route was created dynamically by Amazon VPC Route
    Server."""

    state: Optional[StateRouteOrStr] = Field(default=UNSET, alias="State")
    """The state of the route. The blackhole state indicates that the route's target isn't available (for example, the
    specified gateway isn't attached to the VPC, or the specified NAT instance has been terminated)."""

    vpc_peering_connection_id: Optional[str] = Field(default=UNSET, alias="VpcPeeringConnectionId")
    """The ID of a VPC peering connection."""

    core_network_arn: Optional[str] = Field(default=UNSET, alias="CoreNetworkArn")
    """The Amazon Resource Name (ARN) of the core network."""

    odb_network_arn: Optional[str] = Field(default=UNSET, alias="OdbNetworkArn")
    """The Amazon Resource Name (ARN) of the ODB network."""

    ip_address: Optional[str] = Field(default=UNSET, alias="IpAddress")
    """The next hop IP address for routes propagated by VPC Route Server into VPC route tables."""


class RouteDict(TypedDict):
    destination_cidr_block: NotRequired[str]
    destination_ipv6_cidr_block: NotRequired[str]
    destination_prefix_list_id: NotRequired[str]
    egress_only_internet_gateway_id: NotRequired[str]
    gateway_id: NotRequired[str]
    instance_id: NotRequired[str]
    instance_owner_id: NotRequired[str]
    nat_gateway_id: NotRequired[str]
    transit_gateway_id: NotRequired[str]
    local_gateway_id: NotRequired[str]
    carrier_gateway_id: NotRequired[str]
    network_interface_id: NotRequired[str]
    origin: NotRequired[OriginOrStr]
    state: NotRequired[StateRouteOrStr]
    vpc_peering_connection_id: NotRequired[str]
    core_network_arn: NotRequired[str]
    odb_network_arn: NotRequired[str]
    ip_address: NotRequired[str]
