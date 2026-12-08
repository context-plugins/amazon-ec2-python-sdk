from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.peer_liveness_detection_route_server_bgp_options import PeerLivenessDetectionRouteServerBgpOptionsOrStr


class RouteServerBgpOptions(SdkBaseModel):
    peer_asn: Optional[int] = Field(default=UNSET, alias="PeerAsn")
    """The Border Gateway Protocol (BGP) Autonomous System Number (ASN) for the appliance. Valid values are from 1 to
    4294967295. We recommend using a private ASN in the 64512–65534 (16-bit ASN) or 4200000000–4294967294 (32-bit ASN)
    range."""

    peer_liveness_detection: Optional[PeerLivenessDetectionRouteServerBgpOptionsOrStr] = Field(
        default=UNSET, alias="PeerLivenessDetection"
    )
    """The liveness detection protocol used for the BGP peer. The requested liveness detection protocol for the BGP
    peer. bgp-keepalive: The standard BGP keep alive mechanism (RFC4271) that is stable but may take longer to fail-over
    in cases of network impact or router failure. bfd: An additional Bidirectional Forwarding Detection (BFD) protocol
    (RFC5880) that enables fast failover by using more sensitive liveness detection. Defaults to bgp-keepalive."""


class RouteServerBgpOptionsDict(TypedDict):
    peer_asn: NotRequired[int]
    peer_liveness_detection: NotRequired[PeerLivenessDetectionRouteServerBgpOptionsOrStr]
