from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.currency_code_purchase import CurrencyCodePurchaseOrStr
from .enums.payment_option_purchase import PaymentOptionPurchaseOrStr


class Purchase(SdkBaseModel):
    currency_code: Optional[CurrencyCodePurchaseOrStr] = Field(default=UNSET, alias="CurrencyCode")
    """The currency in which the UpfrontPrice and HourlyPrice amounts are specified. At this time, the only supported
    currency is USD."""

    duration: Optional[int] = Field(default=UNSET, alias="Duration")
    """The duration of the reservation's term in seconds."""

    host_id_set: Optional[list[str]] = Field(default=UNSET, alias="HostIdSet")
    """The IDs of the Dedicated Hosts associated with the reservation."""

    host_reservation_id: Optional[str] = Field(default=UNSET, alias="HostReservationId")
    """The ID of the reservation."""

    hourly_price: Optional[str] = Field(default=UNSET, alias="HourlyPrice")
    """The hourly price of the reservation per hour."""

    instance_family: Optional[str] = Field(default=UNSET, alias="InstanceFamily")
    """The instance family on the Dedicated Host that the reservation can be associated with."""

    payment_option: Optional[PaymentOptionPurchaseOrStr] = Field(default=UNSET, alias="PaymentOption")
    """The payment option for the reservation."""

    upfront_price: Optional[str] = Field(default=UNSET, alias="UpfrontPrice")
    """The upfront price of the reservation."""


class PurchaseDict(TypedDict):
    currency_code: NotRequired[CurrencyCodePurchaseOrStr]
    duration: NotRequired[int]
    host_id_set: NotRequired[list[str]]
    host_reservation_id: NotRequired[str]
    hourly_price: NotRequired[str]
    instance_family: NotRequired[str]
    payment_option: NotRequired[PaymentOptionPurchaseOrStr]
    upfront_price: NotRequired[str]
