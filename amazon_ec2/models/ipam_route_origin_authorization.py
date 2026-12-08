from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel


class IpamRouteOriginAuthorization(SdkBaseModel):
    asn: Optional[str] = Field(default=UNSET, alias="Asn")
    """The Autonomous System Number (ASN) authorized by the ROA."""

    prefix: Optional[str] = Field(default=UNSET, alias="Prefix")
    """The IP address prefix authorized by the ROA in CIDR notation."""

    max_length: Optional[int] = Field(default=UNSET, alias="MaxLength")
    """The maximum prefix length that the ASN is authorized to announce."""

    match: Optional[bool] = Field(default=UNSET, alias="Match")
    """Specifies whether the ROA matches the route announcement."""

    expiration: Optional[RFC3339DateTime] = Field(default=UNSET, alias="Expiration")
    """The expiration date of the ROA."""


class IpamRouteOriginAuthorizationDict(TypedDict):
    asn: NotRequired[str]
    prefix: NotRequired[str]
    max_length: NotRequired[int]
    match: NotRequired[bool]
    expiration: NotRequired[RFC3339DateTime]
