from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class InstanceIpv6Address(SdkBaseModel):
    ipv6_address: Optional[str] = Field(default=UNSET, alias="Ipv6Address")
    """The IPv6 address."""

    is_primary_ipv6: Optional[bool] = Field(default=UNSET, alias="IsPrimaryIpv6")
    """Determines if an IPv6 address associated with a network interface is the primary IPv6 address. When you enable an
    IPv6 GUA address to be a primary IPv6, the first IPv6 GUA will be made the primary IPv6 address until the instance
    is terminated or the network interface is detached. For more information, see RunInstances."""


class InstanceIpv6AddressDict(TypedDict):
    ipv6_address: NotRequired[str]
    is_primary_ipv6: NotRequired[bool]
