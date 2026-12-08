from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .transit_gateway_client_vpn_attachment import (
    TransitGatewayClientVpnAttachment,
    TransitGatewayClientVpnAttachmentDict,
)


class AcceptTransitGatewayClientVpnAttachmentResult(SdkBaseModel):
    transit_gateway_client_vpn_attachment: Optional[TransitGatewayClientVpnAttachment] = Field(
        default=UNSET, alias="TransitGatewayClientVpnAttachment"
    )


class AcceptTransitGatewayClientVpnAttachmentResultDict(TypedDict):
    transit_gateway_client_vpn_attachment: NotRequired[TransitGatewayClientVpnAttachmentDict]
