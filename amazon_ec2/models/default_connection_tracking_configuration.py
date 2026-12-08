from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class DefaultConnectionTrackingConfiguration(SdkBaseModel):
    default_tcp_established_timeout: Optional[int] = Field(default=UNSET, alias="DefaultTcpEstablishedTimeout")
    """Default timeout (in seconds) for idle TCP connections in an established state."""

    default_udp_timeout: Optional[int] = Field(default=UNSET, alias="DefaultUdpTimeout")
    """Default timeout (in seconds) for idle UDP flows that have seen traffic only in a single direction or a single
    request-response transaction."""

    default_udp_stream_timeout: Optional[int] = Field(default=UNSET, alias="DefaultUdpStreamTimeout")
    """Default timeout (in seconds) for idle UDP flows classified as streams which have seen more than one
    request-response transaction."""


class DefaultConnectionTrackingConfigurationDict(TypedDict):
    default_tcp_established_timeout: NotRequired[int]
    default_udp_timeout: NotRequired[int]
    default_udp_stream_timeout: NotRequired[int]
