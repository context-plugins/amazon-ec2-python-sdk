from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ActionReplaceRouteRequest(SdkBaseModel):
    action: Literal["ReplaceRoute"] = Field(default="ReplaceRoute", alias="Action")
    version: Literal["2016-11-15"] = Field(default="2016-11-15", alias="Version")
    destination_prefix_list_id: Optional[str] = Field(default=UNSET, alias="DestinationPrefixListId")
    """The ID of the prefix list for the route."""

    vpc_endpoint_id: Optional[str] = Field(default=UNSET, alias="VpcEndpointId")
    """The ID of a VPC endpoint. Supported for Gateway Load Balancer endpoints only."""

    local_target: Optional[bool] = Field(default=UNSET, alias="LocalTarget")
    """Specifies whether to reset the local route to its default target (local)."""

    transit_gateway_id: Optional[str] = Field(default=UNSET, alias="TransitGatewayId")
    """The ID of a transit gateway."""

    local_gateway_id: Optional[str] = Field(default=UNSET, alias="LocalGatewayId")
    """The ID of the local gateway."""

    carrier_gateway_id: Optional[str] = Field(default=UNSET, alias="CarrierGatewayId")
    """[IPv4 traffic only] The ID of a carrier gateway."""

    core_network_arn: Optional[str] = Field(default=UNSET, alias="CoreNetworkArn")
    """The Amazon Resource Name (ARN) of the core network."""

    odb_network_arn: Optional[str] = Field(default=UNSET, alias="OdbNetworkArn")
    """The Amazon Resource Name (ARN) of the ODB network."""

    dry_run: Optional[bool] = Field(default=UNSET, alias="DryRun")
    """Checks whether you have the required permissions for the action, without actually making the request, and
    provides an error response. If you have the required permissions, the error response is DryRunOperation. Otherwise,
    it is UnauthorizedOperation."""

    route_table_id: str = Field(alias="RouteTableId")
    """The ID of the route table."""

    destination_cidr_block: Optional[str] = Field(default=UNSET, alias="DestinationCidrBlock")
    """The IPv4 CIDR address block used for the destination match. The value that you provide must match the CIDR of an
    existing route in the table."""

    gateway_id: Optional[str] = Field(default=UNSET, alias="GatewayId")
    """The ID of an internet gateway or virtual private gateway."""

    destination_ipv6_cidr_block: Optional[str] = Field(default=UNSET, alias="DestinationIpv6CidrBlock")
    """The IPv6 CIDR address block used for the destination match. The value that you provide must match the CIDR of an
    existing route in the table."""

    egress_only_internet_gateway_id: Optional[str] = Field(default=UNSET, alias="EgressOnlyInternetGatewayId")
    """[IPv6 traffic only] The ID of an egress-only internet gateway."""

    instance_id: Optional[str] = Field(default=UNSET, alias="InstanceId")
    """The ID of a NAT instance in your VPC."""

    network_interface_id: Optional[str] = Field(default=UNSET, alias="NetworkInterfaceId")
    """The ID of a network interface."""

    vpc_peering_connection_id: Optional[str] = Field(default=UNSET, alias="VpcPeeringConnectionId")
    """The ID of a VPC peering connection."""

    nat_gateway_id: Optional[str] = Field(default=UNSET, alias="NatGatewayId")
    """[IPv4 traffic only] The ID of a NAT gateway."""


class ActionReplaceRouteRequestDict(TypedDict):
    action: Literal["ReplaceRoute"]
    version: Literal["2016-11-15"]
    destination_prefix_list_id: NotRequired[str]
    vpc_endpoint_id: NotRequired[str]
    local_target: NotRequired[bool]
    transit_gateway_id: NotRequired[str]
    local_gateway_id: NotRequired[str]
    carrier_gateway_id: NotRequired[str]
    core_network_arn: NotRequired[str]
    odb_network_arn: NotRequired[str]
    dry_run: NotRequired[bool]
    route_table_id: str
    destination_cidr_block: NotRequired[str]
    gateway_id: NotRequired[str]
    destination_ipv6_cidr_block: NotRequired[str]
    egress_only_internet_gateway_id: NotRequired[str]
    instance_id: NotRequired[str]
    network_interface_id: NotRequired[str]
    vpc_peering_connection_id: NotRequired[str]
    nat_gateway_id: NotRequired[str]
