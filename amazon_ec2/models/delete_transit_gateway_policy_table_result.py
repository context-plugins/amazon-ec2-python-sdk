from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .transit_gateway_policy_table import TransitGatewayPolicyTable, TransitGatewayPolicyTableDict


class DeleteTransitGatewayPolicyTableResult(SdkBaseModel):
    transit_gateway_policy_table: Optional[TransitGatewayPolicyTable] = Field(
        default=UNSET, alias="TransitGatewayPolicyTable"
    )


class DeleteTransitGatewayPolicyTableResultDict(TypedDict):
    transit_gateway_policy_table: NotRequired[TransitGatewayPolicyTableDict]
