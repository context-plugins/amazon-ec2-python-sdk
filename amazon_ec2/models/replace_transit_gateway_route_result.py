from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .transit_gateway_route import TransitGatewayRoute, TransitGatewayRouteDict


class ReplaceTransitGatewayRouteResult(SdkBaseModel):
    route: Optional[TransitGatewayRoute] = Field(default=UNSET, alias="Route")


class ReplaceTransitGatewayRouteResultDict(TypedDict):
    route: NotRequired[TransitGatewayRouteDict]
