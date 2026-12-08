from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.currency_code import CurrencyCodeOrStr
from .enums.payment_option import PaymentOptionOrStr


class HostOffering(SdkBaseModel):
    currency_code: Optional[CurrencyCodeOrStr] = Field(default=UNSET, alias="CurrencyCode")
    """The currency of the offering."""

    duration: Optional[int] = Field(default=UNSET, alias="Duration")
    """The duration of the offering (in seconds)."""

    hourly_price: Optional[str] = Field(default=UNSET, alias="HourlyPrice")
    """The hourly price of the offering."""

    instance_family: Optional[str] = Field(default=UNSET, alias="InstanceFamily")
    """The instance family of the offering."""

    offering_id: Optional[str] = Field(default=UNSET, alias="OfferingId")
    """The ID of the offering."""

    payment_option: Optional[PaymentOptionOrStr] = Field(default=UNSET, alias="PaymentOption")
    """The available payment option."""

    upfront_price: Optional[str] = Field(default=UNSET, alias="UpfrontPrice")
    """The upfront price of the offering. Does not apply to No Upfront offerings."""


class HostOfferingDict(TypedDict):
    currency_code: NotRequired[CurrencyCodeOrStr]
    duration: NotRequired[int]
    hourly_price: NotRequired[str]
    instance_family: NotRequired[str]
    offering_id: NotRequired[str]
    payment_option: NotRequired[PaymentOptionOrStr]
    upfront_price: NotRequired[str]
