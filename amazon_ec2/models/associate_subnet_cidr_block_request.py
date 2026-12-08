from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class AssociateSubnetCidrBlockRequest(SdkBaseModel):
    ipv6_ipam_pool_id: Optional[str] = Field(default=UNSET, alias="Ipv6IpamPoolId")
    """An IPv6 IPAM pool ID."""

    ipv6_netmask_length: Optional[int] = Field(default=UNSET, alias="Ipv6NetmaskLength")
    """An IPv6 netmask length."""

    subnet_id: str = Field(alias="SubnetId")
    """The ID of your subnet."""

    ipv6_cidr_block: Optional[str] = Field(default=UNSET, alias="Ipv6CidrBlock")
    """The IPv6 CIDR block for your subnet."""


class AssociateSubnetCidrBlockRequestDict(TypedDict):
    ipv6_ipam_pool_id: NotRequired[str]
    ipv6_netmask_length: NotRequired[int]
    subnet_id: str
    ipv6_cidr_block: NotRequired[str]
