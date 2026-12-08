from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .instance_network_interface_association import (
    InstanceNetworkInterfaceAssociation,
    InstanceNetworkInterfaceAssociationDict,
)


class InstancePrivateIpAddress(SdkBaseModel):
    association: Optional[InstanceNetworkInterfaceAssociation] = Field(default=UNSET, alias="Association")
    primary: Optional[bool] = Field(default=UNSET, alias="Primary")
    """Indicates whether this IPv4 address is the primary private IP address of the network interface."""

    private_dns_name: Optional[str] = Field(default=UNSET, alias="PrivateDnsName")
    """The private IPv4 DNS name."""

    private_ip_address: Optional[str] = Field(default=UNSET, alias="PrivateIpAddress")
    """The private IPv4 address of the network interface."""


class InstancePrivateIpAddressDict(TypedDict):
    association: NotRequired[InstanceNetworkInterfaceAssociationDict]
    primary: NotRequired[bool]
    private_dns_name: NotRequired[str]
    private_ip_address: NotRequired[str]
