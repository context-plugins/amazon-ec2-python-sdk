from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .transit_gateway_peering_attachment import TransitGatewayPeeringAttachment, TransitGatewayPeeringAttachmentDict


class RejectTransitGatewayPeeringAttachmentResult(SdkBaseModel):
    transit_gateway_peering_attachment: Optional[TransitGatewayPeeringAttachment] = Field(
        default=UNSET, alias="TransitGatewayPeeringAttachment"
    )


class RejectTransitGatewayPeeringAttachmentResultDict(TypedDict):
    transit_gateway_peering_attachment: NotRequired[TransitGatewayPeeringAttachmentDict]
