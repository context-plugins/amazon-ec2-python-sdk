from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.currency_code_variant_ebcave import CurrencyCodeVariantEbcaveOrStr
from .purchase import Purchase, PurchaseDict


class GetHostReservationPurchasePreviewResult(SdkBaseModel):
    currency_code: Optional[CurrencyCodeVariantEbcaveOrStr] = Field(default=UNSET, alias="CurrencyCode")
    """The currency in which the totalUpfrontPrice and totalHourlyPrice amounts are specified. At this time, the only
    supported currency is USD."""

    purchase: Optional[list[Purchase]] = Field(default=UNSET, alias="Purchase")
    """The purchase information of the Dedicated Host reservation and the Dedicated Hosts associated with it."""

    total_hourly_price: Optional[str] = Field(default=UNSET, alias="TotalHourlyPrice")
    """The potential total hourly price of the reservation per hour."""

    total_upfront_price: Optional[str] = Field(default=UNSET, alias="TotalUpfrontPrice")
    """The potential total upfront price. This is billed immediately."""


class GetHostReservationPurchasePreviewResultDict(TypedDict):
    currency_code: NotRequired[CurrencyCodeVariantEbcaveOrStr]
    purchase: NotRequired[list[PurchaseDict]]
    total_hourly_price: NotRequired[str]
    total_upfront_price: NotRequired[str]
