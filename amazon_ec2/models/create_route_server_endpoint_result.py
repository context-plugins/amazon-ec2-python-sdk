from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .route_server_endpoint import RouteServerEndpoint, RouteServerEndpointDict


class CreateRouteServerEndpointResult(SdkBaseModel):
    route_server_endpoint: Optional[RouteServerEndpoint] = Field(default=UNSET, alias="RouteServerEndpoint")


class CreateRouteServerEndpointResultDict(TypedDict):
    route_server_endpoint: NotRequired[RouteServerEndpointDict]
