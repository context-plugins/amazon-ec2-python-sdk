from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.currency_code_reserved_instance_limit_price import CurrencyCodeReservedInstanceLimitPriceOrStr


class ReservedInstanceLimitPrice(SdkBaseModel):
    amount: Optional[float] = Field(default=UNSET, alias="Amount")
    """Used for Reserved Instance Marketplace offerings. Specifies the limit price on the total order (instanceCount *
    price)."""

    currency_code: Optional[CurrencyCodeReservedInstanceLimitPriceOrStr] = Field(default=UNSET, alias="CurrencyCode")
    """The currency in which the limitPrice amount is specified. At this time, the only supported currency is USD."""


class ReservedInstanceLimitPriceDict(TypedDict):
    amount: NotRequired[float]
    currency_code: NotRequired[CurrencyCodeReservedInstanceLimitPriceOrStr]
