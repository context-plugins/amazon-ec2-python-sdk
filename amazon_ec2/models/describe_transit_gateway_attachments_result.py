from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .transit_gateway_attachment import TransitGatewayAttachment, TransitGatewayAttachmentDict


class DescribeTransitGatewayAttachmentsResult(SdkBaseModel):
    transit_gateway_attachments: Optional[list[TransitGatewayAttachment]] = Field(
        default=UNSET, alias="TransitGatewayAttachments"
    )
    """Information about the attachments."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """The token to use to retrieve the next page of results. This value is null when there are no more results to
    return."""


class DescribeTransitGatewayAttachmentsResultDict(TypedDict):
    transit_gateway_attachments: NotRequired[list[TransitGatewayAttachmentDict]]
    next_token: NotRequired[str]
