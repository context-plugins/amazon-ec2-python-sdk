from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ActionAssignIpv6AddressesRequest(SdkBaseModel):
    action: Literal["AssignIpv6Addresses"] = Field(default="AssignIpv6Addresses", alias="Action")
    version: Literal["2016-11-15"] = Field(default="2016-11-15", alias="Version")
    ipv6_prefix_count: Optional[int] = Field(default=UNSET, alias="Ipv6PrefixCount")
    """The number of IPv6 prefixes that Amazon Web Services automatically assigns to the network interface. You cannot
    use this option if you use the Ipv6Prefixes option."""

    ipv6_prefixes: Optional[list[str]] = Field(default=UNSET, alias="Ipv6Prefixes")
    """One or more IPv6 prefixes assigned to the network interface. You can't use this option if you use the
    Ipv6PrefixCount option."""

    network_interface_id: str = Field(alias="NetworkInterfaceId")
    """The ID of the network interface."""

    ipv6_addresses: Optional[list[str]] = Field(default=UNSET, alias="Ipv6Addresses")
    """The IPv6 addresses to be assigned to the network interface. You can't use this option if you're specifying a
    number of IPv6 addresses."""

    ipv6_address_count: Optional[int] = Field(default=UNSET, alias="Ipv6AddressCount")
    """The number of additional IPv6 addresses to assign to the network interface. The specified number of IPv6
    addresses are assigned in addition to the existing IPv6 addresses that are already assigned to the network
    interface. Amazon EC2 automatically selects the IPv6 addresses from the subnet range. You can't use this option if
    specifying specific IPv6 addresses."""


class ActionAssignIpv6AddressesRequestDict(TypedDict):
    action: Literal["AssignIpv6Addresses"]
    version: Literal["2016-11-15"]
    ipv6_prefix_count: NotRequired[int]
    ipv6_prefixes: NotRequired[list[str]]
    network_interface_id: str
    ipv6_addresses: NotRequired[list[str]]
    ipv6_address_count: NotRequired[int]
