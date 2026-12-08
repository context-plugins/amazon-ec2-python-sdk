from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ScheduledInstancesIpv6Address(SdkBaseModel):
    ipv6_address: Optional[str] = Field(default=UNSET, alias="Ipv6Address")
    """The IPv6 address."""


class ScheduledInstancesIpv6AddressDict(TypedDict):
    ipv6_address: NotRequired[str]
