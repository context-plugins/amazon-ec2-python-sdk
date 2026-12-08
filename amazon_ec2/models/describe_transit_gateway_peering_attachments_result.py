from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .transit_gateway_peering_attachment import TransitGatewayPeeringAttachment, TransitGatewayPeeringAttachmentDict


class DescribeTransitGatewayPeeringAttachmentsResult(SdkBaseModel):
    transit_gateway_peering_attachments: Optional[list[TransitGatewayPeeringAttachment]] = Field(
        default=UNSET, alias="TransitGatewayPeeringAttachments"
    )
    """The transit gateway peering attachments."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """The token to use to retrieve the next page of results. This value is null when there are no more results to
    return."""


class DescribeTransitGatewayPeeringAttachmentsResultDict(TypedDict):
    transit_gateway_peering_attachments: NotRequired[list[TransitGatewayPeeringAttachmentDict]]
    next_token: NotRequired[str]
