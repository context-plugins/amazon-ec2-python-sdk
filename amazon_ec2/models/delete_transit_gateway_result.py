from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .transit_gateway import TransitGateway, TransitGatewayDict


class DeleteTransitGatewayResult(SdkBaseModel):
    transit_gateway: Optional[TransitGateway] = Field(default=UNSET, alias="TransitGateway")


class DeleteTransitGatewayResultDict(TypedDict):
    transit_gateway: NotRequired[TransitGatewayDict]
