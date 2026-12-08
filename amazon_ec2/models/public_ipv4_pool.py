from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .public_ipv4_pool_range import PublicIpv4PoolRange, PublicIpv4PoolRangeDict
from .tag_model import TagModel, TagModelDict


class PublicIpv4Pool(SdkBaseModel):
    pool_id: Optional[str] = Field(default=UNSET, alias="PoolId")
    """The ID of the address pool."""

    description: Optional[str] = Field(default=UNSET, alias="Description")
    """A description of the address pool."""

    pool_address_ranges: Optional[list[PublicIpv4PoolRange]] = Field(default=UNSET, alias="PoolAddressRanges")
    """The address ranges."""

    total_address_count: Optional[int] = Field(default=UNSET, alias="TotalAddressCount")
    """The total number of addresses."""

    total_available_address_count: Optional[int] = Field(default=UNSET, alias="TotalAvailableAddressCount")
    """The total number of available addresses."""

    network_border_group: Optional[str] = Field(default=UNSET, alias="NetworkBorderGroup")
    """The name of the location from which the address pool is advertised. A network border group is a unique set of
    Availability Zones or Local Zones from where Amazon Web Services advertises public IP addresses."""

    tags: Optional[list[TagModel]] = Field(default=UNSET, alias="Tags")
    """Any tags for the address pool."""


class PublicIpv4PoolDict(TypedDict):
    pool_id: NotRequired[str]
    description: NotRequired[str]
    pool_address_ranges: NotRequired[list[PublicIpv4PoolRangeDict]]
    total_address_count: NotRequired[int]
    total_available_address_count: NotRequired[int]
    network_border_group: NotRequired[str]
    tags: NotRequired[list[TagModelDict]]
