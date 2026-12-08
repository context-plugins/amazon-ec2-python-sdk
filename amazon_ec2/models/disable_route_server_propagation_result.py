from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .route_server_propagation import RouteServerPropagation, RouteServerPropagationDict


class DisableRouteServerPropagationResult(SdkBaseModel):
    route_server_propagation: Optional[RouteServerPropagation] = Field(default=UNSET, alias="RouteServerPropagation")


class DisableRouteServerPropagationResultDict(TypedDict):
    route_server_propagation: NotRequired[RouteServerPropagationDict]
