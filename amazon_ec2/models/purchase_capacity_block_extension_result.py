from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .capacity_block_extension import CapacityBlockExtension, CapacityBlockExtensionDict


class PurchaseCapacityBlockExtensionResult(SdkBaseModel):
    capacity_block_extensions: Optional[list[CapacityBlockExtension]] = Field(
        default=UNSET, alias="CapacityBlockExtensions"
    )
    """The purchased Capacity Block extensions."""


class PurchaseCapacityBlockExtensionResultDict(TypedDict):
    capacity_block_extensions: NotRequired[list[CapacityBlockExtensionDict]]
