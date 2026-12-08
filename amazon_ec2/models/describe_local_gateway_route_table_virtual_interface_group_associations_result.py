from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .local_gateway_route_table_virtual_interface_group_association import (
    LocalGatewayRouteTableVirtualInterfaceGroupAssociation,
    LocalGatewayRouteTableVirtualInterfaceGroupAssociationDict,
)


class DescribeLocalGatewayRouteTableVirtualInterfaceGroupAssociationsResult(SdkBaseModel):
    local_gateway_route_table_virtual_interface_group_associations: Optional[
        list[LocalGatewayRouteTableVirtualInterfaceGroupAssociation]
    ] = Field(default=UNSET, alias="LocalGatewayRouteTableVirtualInterfaceGroupAssociations")
    """Information about the associations."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """The token to use to retrieve the next page of results. This value is null when there are no more results to
    return."""


class DescribeLocalGatewayRouteTableVirtualInterfaceGroupAssociationsResultDict(TypedDict):
    local_gateway_route_table_virtual_interface_group_associations: NotRequired[
        list[LocalGatewayRouteTableVirtualInterfaceGroupAssociationDict]
    ]
    next_token: NotRequired[str]
