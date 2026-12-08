from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.ip_source import IpSourceOrStr
from .enums.ipv6_address_attribute import Ipv6AddressAttributeOrStr
from .vpc_cidr_block_state import VpcCidrBlockState, VpcCidrBlockStateDict


class VpcIpv6CidrBlockAssociation(SdkBaseModel):
    association_id: Optional[str] = Field(default=UNSET, alias="AssociationId")
    """The association ID for the IPv6 CIDR block."""

    ipv6_cidr_block: Optional[str] = Field(default=UNSET, alias="Ipv6CidrBlock")
    """The IPv6 CIDR block."""

    ipv6_cidr_block_state: Optional[VpcCidrBlockState] = Field(default=UNSET, alias="Ipv6CidrBlockState")
    network_border_group: Optional[str] = Field(default=UNSET, alias="NetworkBorderGroup")
    """The name of the unique set of Availability Zones, Local Zones, or Wavelength Zones from which Amazon Web Services
    advertises IP addresses, for example, us-east-1-wl1-bos-wlz-1."""

    ipv6_pool: Optional[str] = Field(default=UNSET, alias="Ipv6Pool")
    """The ID of the IPv6 address pool from which the IPv6 CIDR block is allocated."""

    ipv6_address_attribute: Optional[Ipv6AddressAttributeOrStr] = Field(default=UNSET, alias="Ipv6AddressAttribute")
    """Public IPv6 addresses are those advertised on the internet from Amazon Web Services. Private IP addresses are not
    and cannot be advertised on the internet from Amazon Web Services."""

    ip_source: Optional[IpSourceOrStr] = Field(default=UNSET, alias="IpSource")
    """The source that allocated the IP address space. byoip or amazon indicates public IP address space allocated by
    Amazon or space that you have allocated with Bring your own IP (BYOIP). none indicates private space."""


class VpcIpv6CidrBlockAssociationDict(TypedDict):
    association_id: NotRequired[str]
    ipv6_cidr_block: NotRequired[str]
    ipv6_cidr_block_state: NotRequired[VpcCidrBlockStateDict]
    network_border_group: NotRequired[str]
    ipv6_pool: NotRequired[str]
    ipv6_address_attribute: NotRequired[Ipv6AddressAttributeOrStr]
    ip_source: NotRequired[IpSourceOrStr]
