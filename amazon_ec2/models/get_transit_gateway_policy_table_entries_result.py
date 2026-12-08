from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .transit_gateway_policy_table_entry import TransitGatewayPolicyTableEntry, TransitGatewayPolicyTableEntryDict


class GetTransitGatewayPolicyTableEntriesResult(SdkBaseModel):
    transit_gateway_policy_table_entries: Optional[list[TransitGatewayPolicyTableEntry]] = Field(
        default=UNSET, alias="TransitGatewayPolicyTableEntries"
    )
    """The entries for the transit gateway policy table."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """The token to use to retrieve the next page of results. This value is null when there are no more results to
    return."""


class GetTransitGatewayPolicyTableEntriesResultDict(TypedDict):
    transit_gateway_policy_table_entries: NotRequired[list[TransitGatewayPolicyTableEntryDict]]
    next_token: NotRequired[str]
