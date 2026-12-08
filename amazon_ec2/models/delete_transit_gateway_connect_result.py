from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .transit_gateway_connect import TransitGatewayConnect, TransitGatewayConnectDict


class DeleteTransitGatewayConnectResult(SdkBaseModel):
    transit_gateway_connect: Optional[TransitGatewayConnect] = Field(default=UNSET, alias="TransitGatewayConnect")


class DeleteTransitGatewayConnectResultDict(TypedDict):
    transit_gateway_connect: NotRequired[TransitGatewayConnectDict]
