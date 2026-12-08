from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .local_gateway_route_table import LocalGatewayRouteTable, LocalGatewayRouteTableDict


class DeleteLocalGatewayRouteTableResult(SdkBaseModel):
    local_gateway_route_table: Optional[LocalGatewayRouteTable] = Field(default=UNSET, alias="LocalGatewayRouteTable")


class DeleteLocalGatewayRouteTableResultDict(TypedDict):
    local_gateway_route_table: NotRequired[LocalGatewayRouteTableDict]
