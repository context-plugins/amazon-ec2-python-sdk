from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .transit_gateway_route_table_propagation import (
    TransitGatewayRouteTablePropagation,
    TransitGatewayRouteTablePropagationDict,
)


class GetTransitGatewayRouteTablePropagationsResult(SdkBaseModel):
    transit_gateway_route_table_propagations: Optional[list[TransitGatewayRouteTablePropagation]] = Field(
        default=UNSET, alias="TransitGatewayRouteTablePropagations"
    )
    """Information about the route table propagations."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """The token to use to retrieve the next page of results. This value is null when there are no more results to
    return."""


class GetTransitGatewayRouteTablePropagationsResultDict(TypedDict):
    transit_gateway_route_table_propagations: NotRequired[list[TransitGatewayRouteTablePropagationDict]]
    next_token: NotRequired[str]
