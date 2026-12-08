from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .local_gateway_route import LocalGatewayRoute, LocalGatewayRouteDict


class SearchLocalGatewayRoutesResult(SdkBaseModel):
    routes: Optional[list[LocalGatewayRoute]] = Field(default=UNSET, alias="Routes")
    """Information about the routes."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """The token to use to retrieve the next page of results. This value is null when there are no more results to
    return."""


class SearchLocalGatewayRoutesResultDict(TypedDict):
    routes: NotRequired[list[LocalGatewayRouteDict]]
    next_token: NotRequired[str]
