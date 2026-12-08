from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .transit_gateway_route_table import TransitGatewayRouteTable, TransitGatewayRouteTableDict


class DescribeTransitGatewayRouteTablesResult(SdkBaseModel):
    transit_gateway_route_tables: Optional[list[TransitGatewayRouteTable]] = Field(
        default=UNSET, alias="TransitGatewayRouteTables"
    )
    """Information about the transit gateway route tables."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """The token to use to retrieve the next page of results. This value is null when there are no more results to
    return."""


class DescribeTransitGatewayRouteTablesResultDict(TypedDict):
    transit_gateway_route_tables: NotRequired[list[TransitGatewayRouteTableDict]]
    next_token: NotRequired[str]
