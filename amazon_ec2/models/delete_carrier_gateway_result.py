from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .carrier_gateway import CarrierGateway, CarrierGatewayDict


class DeleteCarrierGatewayResult(SdkBaseModel):
    carrier_gateway: Optional[CarrierGateway] = Field(default=UNSET, alias="CarrierGateway")


class DeleteCarrierGatewayResultDict(TypedDict):
    carrier_gateway: NotRequired[CarrierGatewayDict]
