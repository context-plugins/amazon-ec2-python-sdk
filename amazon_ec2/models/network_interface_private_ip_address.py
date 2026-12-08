from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .network_interface_association import NetworkInterfaceAssociation, NetworkInterfaceAssociationDict


class NetworkInterfacePrivateIpAddress(SdkBaseModel):
    association: Optional[NetworkInterfaceAssociation] = Field(default=UNSET, alias="Association")
    primary: Optional[bool] = Field(default=UNSET, alias="Primary")
    """Indicates whether this IPv4 address is the primary private IPv4 address of the network interface."""

    private_dns_name: Optional[str] = Field(default=UNSET, alias="PrivateDnsName")
    """The private DNS name."""

    private_ip_address: Optional[str] = Field(default=UNSET, alias="PrivateIpAddress")
    """The private IPv4 address."""


class NetworkInterfacePrivateIpAddressDict(TypedDict):
    association: NotRequired[NetworkInterfaceAssociationDict]
    primary: NotRequired[bool]
    private_dns_name: NotRequired[str]
    private_ip_address: NotRequired[str]
