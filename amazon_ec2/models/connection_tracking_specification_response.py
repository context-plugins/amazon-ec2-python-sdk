from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ConnectionTrackingSpecificationResponse(SdkBaseModel):
    tcp_established_timeout: Optional[int] = Field(default=UNSET, alias="TcpEstablishedTimeout")
    """Timeout (in seconds) for idle TCP connections in an established state. Min: 60 seconds. Max: 432000 seconds (5
    days). Default: 350 seconds for Nitro v6 instance types (excluding P6e-GB200); 432000 seconds for all other instance
    types (including P6e-GB200). Recommended: Less than 432000 seconds."""

    udp_stream_timeout: Optional[int] = Field(default=UNSET, alias="UdpStreamTimeout")
    """Timeout (in seconds) for idle UDP flows classified as streams which have seen more than one request-response
    transaction. Min: 60 seconds. Max: 180 seconds (3 minutes). Default: 180 seconds."""

    udp_timeout: Optional[int] = Field(default=UNSET, alias="UdpTimeout")
    """Timeout (in seconds) for idle UDP flows that have seen traffic only in a single direction or a single
    request-response transaction. Min: 30 seconds. Max: 60 seconds. Default: 30 seconds."""


class ConnectionTrackingSpecificationResponseDict(TypedDict):
    tcp_established_timeout: NotRequired[int]
    udp_stream_timeout: NotRequired[int]
    udp_timeout: NotRequired[int]
