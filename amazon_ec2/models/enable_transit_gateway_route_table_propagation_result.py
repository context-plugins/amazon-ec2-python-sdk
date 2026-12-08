from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .transit_gateway_propagation import TransitGatewayPropagation, TransitGatewayPropagationDict


class EnableTransitGatewayRouteTablePropagationResult(SdkBaseModel):
    propagation: Optional[TransitGatewayPropagation] = Field(default=UNSET, alias="Propagation")


class EnableTransitGatewayRouteTablePropagationResultDict(TypedDict):
    propagation: NotRequired[TransitGatewayPropagationDict]
