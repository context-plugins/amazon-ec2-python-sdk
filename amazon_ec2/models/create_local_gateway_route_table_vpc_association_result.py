from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .local_gateway_route_table_vpc_association import (
    LocalGatewayRouteTableVpcAssociation,
    LocalGatewayRouteTableVpcAssociationDict,
)


class CreateLocalGatewayRouteTableVpcAssociationResult(SdkBaseModel):
    local_gateway_route_table_vpc_association: Optional[LocalGatewayRouteTableVpcAssociation] = Field(
        default=UNSET, alias="LocalGatewayRouteTableVpcAssociation"
    )


class CreateLocalGatewayRouteTableVpcAssociationResultDict(TypedDict):
    local_gateway_route_table_vpc_association: NotRequired[LocalGatewayRouteTableVpcAssociationDict]
