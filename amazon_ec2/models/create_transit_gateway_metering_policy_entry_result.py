from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .transit_gateway_metering_policy_entry import (
    TransitGatewayMeteringPolicyEntry,
    TransitGatewayMeteringPolicyEntryDict,
)


class CreateTransitGatewayMeteringPolicyEntryResult(SdkBaseModel):
    transit_gateway_metering_policy_entry: Optional[TransitGatewayMeteringPolicyEntry] = Field(
        default=UNSET, alias="TransitGatewayMeteringPolicyEntry"
    )


class CreateTransitGatewayMeteringPolicyEntryResultDict(TypedDict):
    transit_gateway_metering_policy_entry: NotRequired[TransitGatewayMeteringPolicyEntryDict]
