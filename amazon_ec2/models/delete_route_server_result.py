from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .route_server import RouteServer, RouteServerDict


class DeleteRouteServerResult(SdkBaseModel):
    route_server: Optional[RouteServer] = Field(default=UNSET, alias="RouteServer")


class DeleteRouteServerResultDict(TypedDict):
    route_server: NotRequired[RouteServerDict]
