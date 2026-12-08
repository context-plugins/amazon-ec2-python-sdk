from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.bgp_status import BgpStatusOrStr


class TransitGatewayAttachmentBgpConfiguration(SdkBaseModel):
    transit_gateway_asn: Optional[int] = Field(default=UNSET, alias="TransitGatewayAsn")
    """The transit gateway Autonomous System Number (ASN)."""

    peer_asn: Optional[int] = Field(default=UNSET, alias="PeerAsn")
    """The peer Autonomous System Number (ASN)."""

    transit_gateway_address: Optional[str] = Field(default=UNSET, alias="TransitGatewayAddress")
    """The interior BGP peer IP address for the transit gateway."""

    peer_address: Optional[str] = Field(default=UNSET, alias="PeerAddress")
    """The interior BGP peer IP address for the appliance."""

    bgp_status: Optional[BgpStatusOrStr] = Field(default=UNSET, alias="BgpStatus")
    """The BGP status."""


class TransitGatewayAttachmentBgpConfigurationDict(TypedDict):
    transit_gateway_asn: NotRequired[int]
    peer_asn: NotRequired[int]
    transit_gateway_address: NotRequired[str]
    peer_address: NotRequired[str]
    bgp_status: NotRequired[BgpStatusOrStr]
