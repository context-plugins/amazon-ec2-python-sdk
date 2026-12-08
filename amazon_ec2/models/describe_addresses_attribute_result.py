from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .address_attribute import AddressAttribute, AddressAttributeDict


class DescribeAddressesAttributeResult(SdkBaseModel):
    addresses: Optional[list[AddressAttribute]] = Field(default=UNSET, alias="Addresses")
    """Information about the IP addresses."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """The token to use to retrieve the next page of results. This value is null when there are no more results to
    return."""


class DescribeAddressesAttributeResultDict(TypedDict):
    addresses: NotRequired[list[AddressAttributeDict]]
    next_token: NotRequired[str]
