from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .route_table import RouteTable, RouteTableDict


class CreateRouteTableResult(SdkBaseModel):
    route_table: Optional[RouteTable] = Field(default=UNSET, alias="RouteTable")
    client_token: Optional[str] = Field(default=UNSET, alias="ClientToken")
    """Unique, case-sensitive identifier to ensure the idempotency of the request. Only returned if a client token was
    provided in the request."""


class CreateRouteTableResultDict(TypedDict):
    route_table: NotRequired[RouteTableDict]
    client_token: NotRequired[str]
