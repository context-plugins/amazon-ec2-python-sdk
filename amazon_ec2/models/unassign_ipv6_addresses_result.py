from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class UnassignIpv6AddressesResult(SdkBaseModel):
    network_interface_id: Optional[str] = Field(default=UNSET, alias="NetworkInterfaceId")
    """The ID of the network interface."""

    unassigned_ipv6_addresses: Optional[list[str]] = Field(default=UNSET, alias="UnassignedIpv6Addresses")
    """The IPv6 addresses that have been unassigned from the network interface."""

    unassigned_ipv6_prefixes: Optional[list[str]] = Field(default=UNSET, alias="UnassignedIpv6Prefixes")
    """The IPv6 prefixes that have been unassigned from the network interface."""


class UnassignIpv6AddressesResultDict(TypedDict):
    network_interface_id: NotRequired[str]
    unassigned_ipv6_addresses: NotRequired[list[str]]
    unassigned_ipv6_prefixes: NotRequired[list[str]]
