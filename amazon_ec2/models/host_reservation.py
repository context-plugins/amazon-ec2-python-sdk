from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .enums.currency_code_host_reservation import CurrencyCodeHostReservationOrStr
from .enums.payment_option_host_reservation import PaymentOptionHostReservationOrStr
from .enums.state_host_reservation import StateHostReservationOrStr
from .tag_model import TagModel, TagModelDict


class HostReservation(SdkBaseModel):
    count: Optional[int] = Field(default=UNSET, alias="Count")
    """The number of Dedicated Hosts the reservation is associated with."""

    currency_code: Optional[CurrencyCodeHostReservationOrStr] = Field(default=UNSET, alias="CurrencyCode")
    """The currency in which the upfrontPrice and hourlyPrice amounts are specified. At this time, the only supported
    currency is USD."""

    duration: Optional[int] = Field(default=UNSET, alias="Duration")
    """The length of the reservation's term, specified in seconds. Can be 31536000 (1 year) | 94608000 (3 years)."""

    end: Optional[RFC3339DateTime] = Field(default=UNSET, alias="End")
    """The date and time that the reservation ends."""

    host_id_set: Optional[list[str]] = Field(default=UNSET, alias="HostIdSet")
    """The IDs of the Dedicated Hosts associated with the reservation."""

    host_reservation_id: Optional[str] = Field(default=UNSET, alias="HostReservationId")
    """The ID of the reservation that specifies the associated Dedicated Hosts."""

    hourly_price: Optional[str] = Field(default=UNSET, alias="HourlyPrice")
    """The hourly price of the reservation."""

    instance_family: Optional[str] = Field(default=UNSET, alias="InstanceFamily")
    """The instance family of the Dedicated Host Reservation. The instance family on the Dedicated Host must be the same
    in order for it to benefit from the reservation."""

    offering_id: Optional[str] = Field(default=UNSET, alias="OfferingId")
    """The ID of the reservation. This remains the same regardless of which Dedicated Hosts are associated with it."""

    payment_option: Optional[PaymentOptionHostReservationOrStr] = Field(default=UNSET, alias="PaymentOption")
    """The payment option selected for this reservation."""

    start: Optional[RFC3339DateTime] = Field(default=UNSET, alias="Start")
    """The date and time that the reservation started."""

    state: Optional[StateHostReservationOrStr] = Field(default=UNSET, alias="State")
    """The state of the reservation."""

    upfront_price: Optional[str] = Field(default=UNSET, alias="UpfrontPrice")
    """The upfront price of the reservation."""

    tags: Optional[list[TagModel]] = Field(default=UNSET, alias="Tags")
    """Any tags assigned to the Dedicated Host Reservation."""


class HostReservationDict(TypedDict):
    count: NotRequired[int]
    currency_code: NotRequired[CurrencyCodeHostReservationOrStr]
    duration: NotRequired[int]
    end: NotRequired[RFC3339DateTime]
    host_id_set: NotRequired[list[str]]
    host_reservation_id: NotRequired[str]
    hourly_price: NotRequired[str]
    instance_family: NotRequired[str]
    offering_id: NotRequired[str]
    payment_option: NotRequired[PaymentOptionHostReservationOrStr]
    start: NotRequired[RFC3339DateTime]
    state: NotRequired[StateHostReservationOrStr]
    upfront_price: NotRequired[str]
    tags: NotRequired[list[TagModelDict]]
