from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .transit_gateway_policy_table_entry import TransitGatewayPolicyTableEntry, TransitGatewayPolicyTableEntryDict


class DeleteTransitGatewayPolicyTableEntryResult(SdkBaseModel):
    transit_gateway_policy_table_entry: Optional[TransitGatewayPolicyTableEntry] = Field(
        default=UNSET, alias="TransitGatewayPolicyTableEntry"
    )


class DeleteTransitGatewayPolicyTableEntryResultDict(TypedDict):
    transit_gateway_policy_table_entry: NotRequired[TransitGatewayPolicyTableEntryDict]
