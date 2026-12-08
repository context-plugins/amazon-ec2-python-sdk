from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .transit_gateway_policy_table_entry import TransitGatewayPolicyTableEntry, TransitGatewayPolicyTableEntryDict


class ModifyTransitGatewayPolicyTableEntryResult(SdkBaseModel):
    transit_gateway_policy_table_entry: Optional[TransitGatewayPolicyTableEntry] = Field(
        default=UNSET, alias="TransitGatewayPolicyTableEntry"
    )


class ModifyTransitGatewayPolicyTableEntryResultDict(TypedDict):
    transit_gateway_policy_table_entry: NotRequired[TransitGatewayPolicyTableEntryDict]
