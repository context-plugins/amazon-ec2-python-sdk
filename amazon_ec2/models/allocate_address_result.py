from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.domain import DomainOrStr


class AllocateAddressResult(SdkBaseModel):
    allocation_id: Optional[str] = Field(default=UNSET, alias="AllocationId")
    """The ID that represents the allocation of the Elastic IP address."""

    public_ipv4_pool: Optional[str] = Field(default=UNSET, alias="PublicIpv4Pool")
    """The ID of an address pool that you own."""

    network_border_group: Optional[str] = Field(default=UNSET, alias="NetworkBorderGroup")
    """The set of Availability Zones, Local Zones, or Wavelength Zones from which Amazon Web Services advertises IP
    addresses."""

    domain: Optional[DomainOrStr] = Field(default=UNSET, alias="Domain")
    """The network (vpc)."""

    customer_owned_ip: Optional[str] = Field(default=UNSET, alias="CustomerOwnedIp")
    """The customer-owned IP address."""

    customer_owned_ipv4_pool: Optional[str] = Field(default=UNSET, alias="CustomerOwnedIpv4Pool")
    """The ID of the customer-owned address pool."""

    carrier_ip: Optional[str] = Field(default=UNSET, alias="CarrierIp")
    """The carrier IP address. Available only for network interfaces that reside in a subnet in a Wavelength Zone."""

    public_ip: Optional[str] = Field(default=UNSET, alias="PublicIp")
    """The Amazon-owned IP address. Not available when using an address pool that you own."""


class AllocateAddressResultDict(TypedDict):
    allocation_id: NotRequired[str]
    public_ipv4_pool: NotRequired[str]
    network_border_group: NotRequired[str]
    domain: NotRequired[DomainOrStr]
    customer_owned_ip: NotRequired[str]
    customer_owned_ipv4_pool: NotRequired[str]
    carrier_ip: NotRequired[str]
    public_ip: NotRequired[str]
