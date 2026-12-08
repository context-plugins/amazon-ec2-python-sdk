from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class UnassignPrivateIpAddressesRequest(SdkBaseModel):
    ipv4_prefixes: Optional[list[str]] = Field(default=UNSET, alias="Ipv4Prefixes")
    """The IPv4 prefixes to unassign from the network interface."""

    network_interface_id: str = Field(alias="NetworkInterfaceId")
    """The ID of the network interface."""

    private_ip_addresses: Optional[list[str]] = Field(default=UNSET, alias="PrivateIpAddresses")
    """The secondary private IP addresses to unassign from the network interface. You can specify this option multiple
    times to unassign more than one IP address."""


class UnassignPrivateIpAddressesRequestDict(TypedDict):
    ipv4_prefixes: NotRequired[list[str]]
    network_interface_id: str
    private_ip_addresses: NotRequired[list[str]]
