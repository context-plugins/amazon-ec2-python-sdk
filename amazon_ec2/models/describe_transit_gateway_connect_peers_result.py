from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .transit_gateway_connect_peer import TransitGatewayConnectPeer, TransitGatewayConnectPeerDict


class DescribeTransitGatewayConnectPeersResult(SdkBaseModel):
    transit_gateway_connect_peers: Optional[list[TransitGatewayConnectPeer]] = Field(
        default=UNSET, alias="TransitGatewayConnectPeers"
    )
    """Information about the Connect peers."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """The token to use to retrieve the next page of results. This value is null when there are no more results to
    return."""


class DescribeTransitGatewayConnectPeersResultDict(TypedDict):
    transit_gateway_connect_peers: NotRequired[list[TransitGatewayConnectPeerDict]]
    next_token: NotRequired[str]
