from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .transit_gateway_metering_policy import TransitGatewayMeteringPolicy, TransitGatewayMeteringPolicyDict


class CreateTransitGatewayMeteringPolicyResult(SdkBaseModel):
    transit_gateway_metering_policy: Optional[TransitGatewayMeteringPolicy] = Field(
        default=UNSET, alias="TransitGatewayMeteringPolicy"
    )


class CreateTransitGatewayMeteringPolicyResultDict(TypedDict):
    transit_gateway_metering_policy: NotRequired[TransitGatewayMeteringPolicyDict]
