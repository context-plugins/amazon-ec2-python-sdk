from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .assigned_private_ip_address import AssignedPrivateIpAddress, AssignedPrivateIpAddressDict
from .ipv4_prefix_specification import Ipv4PrefixSpecification, Ipv4PrefixSpecificationDict


class AssignPrivateIpAddressesResult(SdkBaseModel):
    network_interface_id: Optional[str] = Field(default=UNSET, alias="NetworkInterfaceId")
    """The ID of the network interface."""

    assigned_private_ip_addresses: Optional[list[AssignedPrivateIpAddress]] = Field(
        default=UNSET, alias="AssignedPrivateIpAddresses"
    )
    """The private IP addresses assigned to the network interface."""

    assigned_ipv4_prefixes: Optional[list[Ipv4PrefixSpecification]] = Field(default=UNSET, alias="AssignedIpv4Prefixes")
    """The IPv4 prefixes that are assigned to the network interface."""


class AssignPrivateIpAddressesResultDict(TypedDict):
    network_interface_id: NotRequired[str]
    assigned_private_ip_addresses: NotRequired[list[AssignedPrivateIpAddressDict]]
    assigned_ipv4_prefixes: NotRequired[list[Ipv4PrefixSpecificationDict]]
