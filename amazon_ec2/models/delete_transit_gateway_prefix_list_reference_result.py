from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .transit_gateway_prefix_list_reference import (
    TransitGatewayPrefixListReference,
    TransitGatewayPrefixListReferenceDict,
)


class DeleteTransitGatewayPrefixListReferenceResult(SdkBaseModel):
    transit_gateway_prefix_list_reference: Optional[TransitGatewayPrefixListReference] = Field(
        default=UNSET, alias="TransitGatewayPrefixListReference"
    )


class DeleteTransitGatewayPrefixListReferenceResultDict(TypedDict):
    transit_gateway_prefix_list_reference: NotRequired[TransitGatewayPrefixListReferenceDict]
