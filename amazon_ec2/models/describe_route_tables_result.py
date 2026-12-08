from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .route_table import RouteTable, RouteTableDict


class DescribeRouteTablesResult(SdkBaseModel):
    route_tables: Optional[list[RouteTable]] = Field(default=UNSET, alias="RouteTables")
    """Information about the route tables."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """The token to include in another request to get the next page of items. This value is null when there are no more
    items to return."""


class DescribeRouteTablesResultDict(TypedDict):
    route_tables: NotRequired[list[RouteTableDict]]
    next_token: NotRequired[str]
