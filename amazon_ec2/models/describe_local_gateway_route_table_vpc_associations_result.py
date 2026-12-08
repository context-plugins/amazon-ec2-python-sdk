from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .local_gateway_route_table_vpc_association import (
    LocalGatewayRouteTableVpcAssociation,
    LocalGatewayRouteTableVpcAssociationDict,
)


class DescribeLocalGatewayRouteTableVpcAssociationsResult(SdkBaseModel):
    local_gateway_route_table_vpc_associations: Optional[list[LocalGatewayRouteTableVpcAssociation]] = Field(
        default=UNSET, alias="LocalGatewayRouteTableVpcAssociations"
    )
    """Information about the associations."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """The token to use to retrieve the next page of results. This value is null when there are no more results to
    return."""


class DescribeLocalGatewayRouteTableVpcAssociationsResultDict(TypedDict):
    local_gateway_route_table_vpc_associations: NotRequired[list[LocalGatewayRouteTableVpcAssociationDict]]
    next_token: NotRequired[str]
