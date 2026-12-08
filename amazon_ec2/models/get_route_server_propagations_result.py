from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .route_server_propagation import RouteServerPropagation, RouteServerPropagationDict


class GetRouteServerPropagationsResult(SdkBaseModel):
    route_server_propagations: Optional[list[RouteServerPropagation]] = Field(
        default=UNSET, alias="RouteServerPropagations"
    )
    """Information about the route propagations for the specified route server."""


class GetRouteServerPropagationsResultDict(TypedDict):
    route_server_propagations: NotRequired[list[RouteServerPropagationDict]]
