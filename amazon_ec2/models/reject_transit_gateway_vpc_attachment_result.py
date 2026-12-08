from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .transit_gateway_vpc_attachment import TransitGatewayVpcAttachment, TransitGatewayVpcAttachmentDict


class RejectTransitGatewayVpcAttachmentResult(SdkBaseModel):
    transit_gateway_vpc_attachment: Optional[TransitGatewayVpcAttachment] = Field(
        default=UNSET, alias="TransitGatewayVpcAttachment"
    )


class RejectTransitGatewayVpcAttachmentResultDict(TypedDict):
    transit_gateway_vpc_attachment: NotRequired[TransitGatewayVpcAttachmentDict]
