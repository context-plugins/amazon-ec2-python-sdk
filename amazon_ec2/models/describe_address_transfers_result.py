from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .address_transfer import AddressTransfer, AddressTransferDict


class DescribeAddressTransfersResult(SdkBaseModel):
    address_transfers: Optional[list[AddressTransfer]] = Field(default=UNSET, alias="AddressTransfers")
    """The Elastic IP address transfer."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """Specify the pagination token from a previous request to retrieve the next page of results."""


class DescribeAddressTransfersResultDict(TypedDict):
    address_transfers: NotRequired[list[AddressTransferDict]]
    next_token: NotRequired[str]
