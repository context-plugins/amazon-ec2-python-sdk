from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class Ipv6PrefixSpecificationResponse(SdkBaseModel):
    ipv6_prefix: Optional[str] = Field(default=UNSET, alias="Ipv6Prefix")
    """The IPv6 delegated prefixes assigned to the network interface."""


class Ipv6PrefixSpecificationResponseDict(TypedDict):
    ipv6_prefix: NotRequired[str]
