from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .transit_gateway_metering_policy_entry import (
    TransitGatewayMeteringPolicyEntry,
    TransitGatewayMeteringPolicyEntryDict,
)


class GetTransitGatewayMeteringPolicyEntriesResult(SdkBaseModel):
    transit_gateway_metering_policy_entries: Optional[list[TransitGatewayMeteringPolicyEntry]] = Field(
        default=UNSET, alias="TransitGatewayMeteringPolicyEntries"
    )
    """Information about the transit gateway metering policy entries."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """The token to use to retrieve the next page of results. This value is null when there are no more results to
    return."""


class GetTransitGatewayMeteringPolicyEntriesResultDict(TypedDict):
    transit_gateway_metering_policy_entries: NotRequired[list[TransitGatewayMeteringPolicyEntryDict]]
    next_token: NotRequired[str]
