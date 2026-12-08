from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .transit_gateway_route_table import TransitGatewayRouteTable, TransitGatewayRouteTableDict


class CreateTransitGatewayRouteTableResult(SdkBaseModel):
    transit_gateway_route_table: Optional[TransitGatewayRouteTable] = Field(
        default=UNSET, alias="TransitGatewayRouteTable"
    )


class CreateTransitGatewayRouteTableResultDict(TypedDict):
    transit_gateway_route_table: NotRequired[TransitGatewayRouteTableDict]
