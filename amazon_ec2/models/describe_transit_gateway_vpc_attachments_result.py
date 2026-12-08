from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .transit_gateway_vpc_attachment import TransitGatewayVpcAttachment, TransitGatewayVpcAttachmentDict


class DescribeTransitGatewayVpcAttachmentsResult(SdkBaseModel):
    transit_gateway_vpc_attachments: Optional[list[TransitGatewayVpcAttachment]] = Field(
        default=UNSET, alias="TransitGatewayVpcAttachments"
    )
    """Information about the VPC attachments."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """The token to use to retrieve the next page of results. This value is null when there are no more results to
    return."""


class DescribeTransitGatewayVpcAttachmentsResultDict(TypedDict):
    transit_gateway_vpc_attachments: NotRequired[list[TransitGatewayVpcAttachmentDict]]
    next_token: NotRequired[str]
