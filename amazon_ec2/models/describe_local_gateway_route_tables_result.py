from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .local_gateway_route_table import LocalGatewayRouteTable, LocalGatewayRouteTableDict


class DescribeLocalGatewayRouteTablesResult(SdkBaseModel):
    local_gateway_route_tables: Optional[list[LocalGatewayRouteTable]] = Field(
        default=UNSET, alias="LocalGatewayRouteTables"
    )
    """Information about the local gateway route tables."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """The token to use to retrieve the next page of results. This value is null when there are no more results to
    return."""


class DescribeLocalGatewayRouteTablesResultDict(TypedDict):
    local_gateway_route_tables: NotRequired[list[LocalGatewayRouteTableDict]]
    next_token: NotRequired[str]
