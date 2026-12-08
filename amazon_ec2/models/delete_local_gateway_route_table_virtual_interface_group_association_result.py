from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .local_gateway_route_table_virtual_interface_group_association import (
    LocalGatewayRouteTableVirtualInterfaceGroupAssociation,
    LocalGatewayRouteTableVirtualInterfaceGroupAssociationDict,
)


class DeleteLocalGatewayRouteTableVirtualInterfaceGroupAssociationResult(SdkBaseModel):
    local_gateway_route_table_virtual_interface_group_association: Optional[
        LocalGatewayRouteTableVirtualInterfaceGroupAssociation
    ] = Field(default=UNSET, alias="LocalGatewayRouteTableVirtualInterfaceGroupAssociation")


class DeleteLocalGatewayRouteTableVirtualInterfaceGroupAssociationResultDict(TypedDict):
    local_gateway_route_table_virtual_interface_group_association: NotRequired[
        LocalGatewayRouteTableVirtualInterfaceGroupAssociationDict
    ]
