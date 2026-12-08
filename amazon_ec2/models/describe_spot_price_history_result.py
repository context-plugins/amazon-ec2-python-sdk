from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .spot_price import SpotPrice, SpotPriceDict


class DescribeSpotPriceHistoryResult(SdkBaseModel):
    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """The token to include in another request to get the next page of items. This value is an empty string ("") or null
    when there are no more items to return."""

    spot_price_history: Optional[list[SpotPrice]] = Field(default=UNSET, alias="SpotPriceHistory")
    """The historical Spot prices."""


class DescribeSpotPriceHistoryResultDict(TypedDict):
    next_token: NotRequired[str]
    spot_price_history: NotRequired[list[SpotPriceDict]]
