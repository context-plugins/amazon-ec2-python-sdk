from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .transit_gateway_attachment_propagation import (
    TransitGatewayAttachmentPropagation,
    TransitGatewayAttachmentPropagationDict,
)


class GetTransitGatewayAttachmentPropagationsResult(SdkBaseModel):
    transit_gateway_attachment_propagations: Optional[list[TransitGatewayAttachmentPropagation]] = Field(
        default=UNSET, alias="TransitGatewayAttachmentPropagations"
    )
    """Information about the propagation route tables."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """The token to use to retrieve the next page of results. This value is null when there are no more results to
    return."""


class GetTransitGatewayAttachmentPropagationsResultDict(TypedDict):
    transit_gateway_attachment_propagations: NotRequired[list[TransitGatewayAttachmentPropagationDict]]
    next_token: NotRequired[str]
