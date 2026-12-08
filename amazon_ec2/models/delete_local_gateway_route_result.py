from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .local_gateway_route import LocalGatewayRoute, LocalGatewayRouteDict


class DeleteLocalGatewayRouteResult(SdkBaseModel):
    route: Optional[LocalGatewayRoute] = Field(default=UNSET, alias="Route")


class DeleteLocalGatewayRouteResultDict(TypedDict):
    route: NotRequired[LocalGatewayRouteDict]
