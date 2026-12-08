from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class InstanceIpv6AddressRequest(SdkBaseModel):
    ipv6_address: Optional[str] = Field(default=UNSET, alias="Ipv6Address")
    """The IPv6 address."""


class InstanceIpv6AddressRequestDict(TypedDict):
    ipv6_address: NotRequired[str]
