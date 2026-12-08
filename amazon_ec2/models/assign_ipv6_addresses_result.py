from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class AssignIpv6AddressesResult(SdkBaseModel):
    assigned_ipv6_addresses: Optional[list[str]] = Field(default=UNSET, alias="AssignedIpv6Addresses")
    """The new IPv6 addresses assigned to the network interface. Existing IPv6 addresses that were assigned to the
    network interface before the request are not included."""

    assigned_ipv6_prefixes: Optional[list[str]] = Field(default=UNSET, alias="AssignedIpv6Prefixes")
    """The IPv6 prefixes that are assigned to the network interface."""

    network_interface_id: Optional[str] = Field(default=UNSET, alias="NetworkInterfaceId")
    """The ID of the network interface."""


class AssignIpv6AddressesResultDict(TypedDict):
    assigned_ipv6_addresses: NotRequired[list[str]]
    assigned_ipv6_prefixes: NotRequired[list[str]]
    network_interface_id: NotRequired[str]
