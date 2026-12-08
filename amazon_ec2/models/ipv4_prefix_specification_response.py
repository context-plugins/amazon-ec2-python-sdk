from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class Ipv4PrefixSpecificationResponse(SdkBaseModel):
    ipv4_prefix: Optional[str] = Field(default=UNSET, alias="Ipv4Prefix")
    """The IPv4 delegated prefixes assigned to the network interface."""


class Ipv4PrefixSpecificationResponseDict(TypedDict):
    ipv4_prefix: NotRequired[str]
