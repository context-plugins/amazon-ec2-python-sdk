from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class IpamRouteOriginAuthorizationInfo(SdkBaseModel):
    cidr: Optional[str] = Field(default=UNSET, alias="Cidr")
    """The IP address prefix in CIDR notation authorized by the ROA."""

    asn: Optional[str] = Field(default=UNSET, alias="Asn")
    """The Autonomous System Number (ASN) authorized to originate the prefix."""

    max_length: Optional[int] = Field(default=UNSET, alias="MaxLength")
    """The maximum prefix length that the ASN is authorized to announce."""


class IpamRouteOriginAuthorizationInfoDict(TypedDict):
    cidr: NotRequired[str]
    asn: NotRequired[str]
    max_length: NotRequired[int]
