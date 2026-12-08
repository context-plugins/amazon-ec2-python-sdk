from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .transit_gateway_prefix_list_reference import (
    TransitGatewayPrefixListReference,
    TransitGatewayPrefixListReferenceDict,
)


class GetTransitGatewayPrefixListReferencesResult(SdkBaseModel):
    transit_gateway_prefix_list_references: Optional[list[TransitGatewayPrefixListReference]] = Field(
        default=UNSET, alias="TransitGatewayPrefixListReferences"
    )
    """Information about the prefix list references."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """The token to use to retrieve the next page of results. This value is null when there are no more results to
    return."""


class GetTransitGatewayPrefixListReferencesResultDict(TypedDict):
    transit_gateway_prefix_list_references: NotRequired[list[TransitGatewayPrefixListReferenceDict]]
    next_token: NotRequired[str]
