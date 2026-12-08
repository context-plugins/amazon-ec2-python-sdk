from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.state_amazon_elastic_compute_cloud_local_gateway_route_api import (
    StateAmazonElasticComputeCloudLocalGatewayRouteApiOrStr,
)
from .enums.type_amazon_elastic_compute_cloud_local_gateway_route_api import (
    TypeAmazonElasticComputeCloudLocalGatewayRouteApiOrStr,
)


class LocalGatewayRoute(SdkBaseModel):
    destination_cidr_block: Optional[str] = Field(default=UNSET, alias="DestinationCidrBlock")
    """The CIDR block used for destination matches."""

    local_gateway_virtual_interface_group_id: Optional[str] = Field(
        default=UNSET, alias="LocalGatewayVirtualInterfaceGroupId"
    )
    """The ID of the virtual interface group."""

    type_: Optional[TypeAmazonElasticComputeCloudLocalGatewayRouteApiOrStr] = Field(default=UNSET, alias="Type")
    """The route type."""

    state: Optional[StateAmazonElasticComputeCloudLocalGatewayRouteApiOrStr] = Field(default=UNSET, alias="State")
    """The state of the route."""

    local_gateway_route_table_id: Optional[str] = Field(default=UNSET, alias="LocalGatewayRouteTableId")
    """The ID of the local gateway route table."""

    local_gateway_route_table_arn: Optional[str] = Field(default=UNSET, alias="LocalGatewayRouteTableArn")
    """The Amazon Resource Name (ARN) of the local gateway route table."""

    owner_id: Optional[str] = Field(default=UNSET, alias="OwnerId")
    """The ID of the Amazon Web Services account that owns the local gateway route."""

    subnet_id: Optional[str] = Field(default=UNSET, alias="SubnetId")
    """The ID of the subnet."""

    coip_pool_id: Optional[str] = Field(default=UNSET, alias="CoipPoolId")
    """The ID of the customer-owned address pool."""

    network_interface_id: Optional[str] = Field(default=UNSET, alias="NetworkInterfaceId")
    """The ID of the network interface."""

    destination_prefix_list_id: Optional[str] = Field(default=UNSET, alias="DestinationPrefixListId")
    """The ID of the prefix list."""


class LocalGatewayRouteDict(TypedDict):
    destination_cidr_block: NotRequired[str]
    local_gateway_virtual_interface_group_id: NotRequired[str]
    type_: NotRequired[TypeAmazonElasticComputeCloudLocalGatewayRouteApiOrStr]
    state: NotRequired[StateAmazonElasticComputeCloudLocalGatewayRouteApiOrStr]
    local_gateway_route_table_id: NotRequired[str]
    local_gateway_route_table_arn: NotRequired[str]
    owner_id: NotRequired[str]
    subnet_id: NotRequired[str]
    coip_pool_id: NotRequired[str]
    network_interface_id: NotRequired[str]
    destination_prefix_list_id: NotRequired[str]
