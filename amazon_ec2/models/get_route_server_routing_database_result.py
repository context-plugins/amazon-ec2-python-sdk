from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .route_server_route import RouteServerRoute, RouteServerRouteDict


class GetRouteServerRoutingDatabaseResult(SdkBaseModel):
    are_routes_persisted: Optional[bool] = Field(default=UNSET, alias="AreRoutesPersisted")
    """Indicates whether routes are being persisted in the routing database."""

    routes: Optional[list[RouteServerRoute]] = Field(default=UNSET, alias="Routes")
    """The collection of routes in the route server's routing database."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """The token to use to retrieve the next page of results. This value is null when there are no more results to
    return."""


class GetRouteServerRoutingDatabaseResultDict(TypedDict):
    are_routes_persisted: NotRequired[bool]
    routes: NotRequired[list[RouteServerRouteDict]]
    next_token: NotRequired[str]
