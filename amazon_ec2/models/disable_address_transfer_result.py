from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .address_transfer import AddressTransfer, AddressTransferDict


class DisableAddressTransferResult(SdkBaseModel):
    address_transfer: Optional[AddressTransfer] = Field(default=UNSET, alias="AddressTransfer")


class DisableAddressTransferResultDict(TypedDict):
    address_transfer: NotRequired[AddressTransferDict]
