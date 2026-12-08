from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .transit_gateway_connect_peer import TransitGatewayConnectPeer, TransitGatewayConnectPeerDict


class DeleteTransitGatewayConnectPeerResult(SdkBaseModel):
    transit_gateway_connect_peer: Optional[TransitGatewayConnectPeer] = Field(
        default=UNSET, alias="TransitGatewayConnectPeer"
    )


class DeleteTransitGatewayConnectPeerResultDict(TypedDict):
    transit_gateway_connect_peer: NotRequired[TransitGatewayConnectPeerDict]
