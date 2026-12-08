from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .transit_gateway_connect import TransitGatewayConnect, TransitGatewayConnectDict


class CreateTransitGatewayConnectResult(SdkBaseModel):
    transit_gateway_connect: Optional[TransitGatewayConnect] = Field(default=UNSET, alias="TransitGatewayConnect")


class CreateTransitGatewayConnectResultDict(TypedDict):
    transit_gateway_connect: NotRequired[TransitGatewayConnectDict]
