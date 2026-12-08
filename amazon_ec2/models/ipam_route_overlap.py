from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel


class IpamRouteOverlap(SdkBaseModel):
    prefix: Optional[str] = Field(default=UNSET, alias="Prefix")
    """The overlapping IP address prefix in CIDR notation."""

    asn: Optional[str] = Field(default=UNSET, alias="Asn")
    """The ASN originating the overlapping route."""

    detected_at: Optional[RFC3339DateTime] = Field(default=UNSET, alias="DetectedAt")
    """The time when the overlap was detected."""


class IpamRouteOverlapDict(TypedDict):
    prefix: NotRequired[str]
    asn: NotRequired[str]
    detected_at: NotRequired[RFC3339DateTime]
