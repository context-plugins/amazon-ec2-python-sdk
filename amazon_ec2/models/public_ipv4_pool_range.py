from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class PublicIpv4PoolRange(SdkBaseModel):
    first_address: Optional[str] = Field(default=UNSET, alias="FirstAddress")
    """The first IP address in the range."""

    last_address: Optional[str] = Field(default=UNSET, alias="LastAddress")
    """The last IP address in the range."""

    address_count: Optional[int] = Field(default=UNSET, alias="AddressCount")
    """The number of addresses in the range."""

    available_address_count: Optional[int] = Field(default=UNSET, alias="AvailableAddressCount")
    """The number of available addresses in the range."""


class PublicIpv4PoolRangeDict(TypedDict):
    first_address: NotRequired[str]
    last_address: NotRequired[str]
    address_count: NotRequired[int]
    available_address_count: NotRequired[int]
