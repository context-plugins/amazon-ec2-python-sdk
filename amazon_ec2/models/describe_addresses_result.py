from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .address import Address, AddressDict


class DescribeAddressesResult(SdkBaseModel):
    addresses: Optional[list[Address]] = Field(default=UNSET, alias="Addresses")
    """Information about the Elastic IP addresses."""


class DescribeAddressesResultDict(TypedDict):
    addresses: NotRequired[list[AddressDict]]
