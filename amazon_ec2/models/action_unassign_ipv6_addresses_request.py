from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ActionUnassignIpv6AddressesRequest(SdkBaseModel):
    action: Literal["UnassignIpv6Addresses"] = Field(default="UnassignIpv6Addresses", alias="Action")
    version: Literal["2016-11-15"] = Field(default="2016-11-15", alias="Version")
    ipv6_prefixes: Optional[list[str]] = Field(default=UNSET, alias="Ipv6Prefixes")
    """The IPv6 prefixes to unassign from the network interface."""

    network_interface_id: str = Field(alias="NetworkInterfaceId")
    """The ID of the network interface."""

    ipv6_addresses: Optional[list[str]] = Field(default=UNSET, alias="Ipv6Addresses")
    """The IPv6 addresses to unassign from the network interface."""


class ActionUnassignIpv6AddressesRequestDict(TypedDict):
    action: Literal["UnassignIpv6Addresses"]
    version: Literal["2016-11-15"]
    ipv6_prefixes: NotRequired[list[str]]
    network_interface_id: str
    ipv6_addresses: NotRequired[list[str]]
