from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .address_attribute import AddressAttribute, AddressAttributeDict


class ResetAddressAttributeResult(SdkBaseModel):
    address: Optional[AddressAttribute] = Field(default=UNSET, alias="Address")


class ResetAddressAttributeResultDict(TypedDict):
    address: NotRequired[AddressAttributeDict]
