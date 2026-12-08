from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ActionAssignPrivateIpAddressesRequest(SdkBaseModel):
    action: Literal["AssignPrivateIpAddresses"] = Field(default="AssignPrivateIpAddresses", alias="Action")
    version: Literal["2016-11-15"] = Field(default="2016-11-15", alias="Version")
    ipv4_prefixes: Optional[list[str]] = Field(default=UNSET, alias="Ipv4Prefixes")
    """One or more IPv4 prefixes assigned to the network interface. You can't use this option if you use the
    Ipv4PrefixCount option."""

    ipv4_prefix_count: Optional[int] = Field(default=UNSET, alias="Ipv4PrefixCount")
    """The number of IPv4 prefixes that Amazon Web Services automatically assigns to the network interface. You can't
    use this option if you use the Ipv4 Prefixes option."""

    network_interface_id: str = Field(alias="NetworkInterfaceId")
    """The ID of the network interface."""

    private_ip_addresses: Optional[list[str]] = Field(default=UNSET, alias="PrivateIpAddresses")
    """The IP addresses to be assigned as a secondary private IP address to the network interface. You can't specify
    this parameter when also specifying a number of secondary IP addresses. If you don't specify an IP address, Amazon
    EC2 automatically selects an IP address within the subnet range."""

    secondary_private_ip_address_count: Optional[int] = Field(default=UNSET, alias="SecondaryPrivateIpAddressCount")
    """The number of secondary IP addresses to assign to the network interface. You can't specify this parameter when
    also specifying private IP addresses."""

    allow_reassignment: Optional[bool] = Field(default=UNSET, alias="AllowReassignment")
    """Indicates whether to allow an IP address that is already assigned to another network interface or instance to be
    reassigned to the specified network interface."""


class ActionAssignPrivateIpAddressesRequestDict(TypedDict):
    action: Literal["AssignPrivateIpAddresses"]
    version: Literal["2016-11-15"]
    ipv4_prefixes: NotRequired[list[str]]
    ipv4_prefix_count: NotRequired[int]
    network_interface_id: str
    private_ip_addresses: NotRequired[list[str]]
    secondary_private_ip_address_count: NotRequired[int]
    allow_reassignment: NotRequired[bool]
