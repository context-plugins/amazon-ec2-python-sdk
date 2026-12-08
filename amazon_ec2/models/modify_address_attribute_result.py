from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .address_attribute import AddressAttribute, AddressAttributeDict


class ModifyAddressAttributeResult(SdkBaseModel):
    address: Optional[AddressAttribute] = Field(default=UNSET, alias="Address")


class ModifyAddressAttributeResultDict(TypedDict):
    address: NotRequired[AddressAttributeDict]
