from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class PricingDetail(SdkBaseModel):
    count: Optional[int] = Field(default=UNSET, alias="Count")
    """The number of reservations available for the price."""

    price: Optional[float] = Field(default=UNSET, alias="Price")
    """The price per instance."""


class PricingDetailDict(TypedDict):
    count: NotRequired[int]
    price: NotRequired[float]
