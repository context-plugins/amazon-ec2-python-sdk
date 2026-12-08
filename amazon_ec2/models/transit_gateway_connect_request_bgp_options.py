from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class TransitGatewayConnectRequestBgpOptions(SdkBaseModel):
    peer_asn: Optional[int] = Field(default=UNSET, alias="PeerAsn")
    """The peer Autonomous System Number (ASN)."""


class TransitGatewayConnectRequestBgpOptionsDict(TypedDict):
    peer_asn: NotRequired[int]
