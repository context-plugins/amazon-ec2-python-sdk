from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.currency_code_variant_ebcave import CurrencyCodeVariantEbcaveOrStr
from .purchase import Purchase, PurchaseDict


class PurchaseHostReservationResult(SdkBaseModel):
    client_token: Optional[str] = Field(default=UNSET, alias="ClientToken")
    """Unique, case-sensitive identifier that you provide to ensure the idempotency of the request. For more
    information, see Ensuring Idempotency."""

    currency_code: Optional[CurrencyCodeVariantEbcaveOrStr] = Field(default=UNSET, alias="CurrencyCode")
    """The currency in which the totalUpfrontPrice and totalHourlyPrice amounts are specified. At this time, the only
    supported currency is USD."""

    purchase: Optional[list[Purchase]] = Field(default=UNSET, alias="Purchase")
    """Describes the details of the purchase."""

    total_hourly_price: Optional[str] = Field(default=UNSET, alias="TotalHourlyPrice")
    """The total hourly price of the reservation calculated per hour."""

    total_upfront_price: Optional[str] = Field(default=UNSET, alias="TotalUpfrontPrice")
    """The total amount charged to your account when you purchase the reservation."""


class PurchaseHostReservationResultDict(TypedDict):
    client_token: NotRequired[str]
    currency_code: NotRequired[CurrencyCodeVariantEbcaveOrStr]
    purchase: NotRequired[list[PurchaseDict]]
    total_hourly_price: NotRequired[str]
    total_upfront_price: NotRequired[str]
