from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.market_type import MarketTypeOrStr


class ReservedCapacityFallbackOptionsRequest(SdkBaseModel):
    market_types: Optional[list[MarketTypeOrStr]] = Field(default=UNSET, alias="MarketTypes")
    """The instance purchasing options to fall back to when the reserved capacity is not enough to meet the target
    capacity. The only supported value is on-demand, which launches On-Demand Instances to fulfill the remaining target
    capacity."""


class ReservedCapacityFallbackOptionsRequestDict(TypedDict):
    market_types: NotRequired[list[MarketTypeOrStr]]
