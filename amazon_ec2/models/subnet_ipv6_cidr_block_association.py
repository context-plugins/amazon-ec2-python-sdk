from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.ip_source import IpSourceOrStr
from .enums.ipv6_address_attribute import Ipv6AddressAttributeOrStr
from .subnet_cidr_block_state import SubnetCidrBlockState, SubnetCidrBlockStateDict


class SubnetIpv6CidrBlockAssociation(SdkBaseModel):
    association_id: Optional[str] = Field(default=UNSET, alias="AssociationId")
    """The ID of the association."""

    ipv6_cidr_block: Optional[str] = Field(default=UNSET, alias="Ipv6CidrBlock")
    """The IPv6 CIDR block."""

    ipv6_cidr_block_state: Optional[SubnetCidrBlockState] = Field(default=UNSET, alias="Ipv6CidrBlockState")
    ipv6_address_attribute: Optional[Ipv6AddressAttributeOrStr] = Field(default=UNSET, alias="Ipv6AddressAttribute")
    """Public IPv6 addresses are those advertised on the internet from Amazon Web Services. Private IP addresses are not
    and cannot be advertised on the internet from Amazon Web Services."""

    ip_source: Optional[IpSourceOrStr] = Field(default=UNSET, alias="IpSource")
    """The source that allocated the IP address space. byoip or amazon indicates public IP address space allocated by
    Amazon or space that you have allocated with Bring your own IP (BYOIP). none indicates private space."""


class SubnetIpv6CidrBlockAssociationDict(TypedDict):
    association_id: NotRequired[str]
    ipv6_cidr_block: NotRequired[str]
    ipv6_cidr_block_state: NotRequired[SubnetCidrBlockStateDict]
    ipv6_address_attribute: NotRequired[Ipv6AddressAttributeOrStr]
    ip_source: NotRequired[IpSourceOrStr]
