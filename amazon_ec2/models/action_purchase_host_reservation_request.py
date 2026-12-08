from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.currency_code_variant_vwvmsd import CurrencyCodeVariantVwvmsdOrStr
from .tag_specification import TagSpecification, TagSpecificationDict


class ActionPurchaseHostReservationRequest(SdkBaseModel):
    action: Literal["PurchaseHostReservation"] = Field(default="PurchaseHostReservation", alias="Action")
    version: Literal["2016-11-15"] = Field(default="2016-11-15", alias="Version")
    client_token: Optional[str] = Field(default=UNSET, alias="ClientToken")
    """Unique, case-sensitive identifier that you provide to ensure the idempotency of the request. For more
    information, see Ensuring Idempotency."""

    currency_code: Optional[CurrencyCodeVariantVwvmsdOrStr] = Field(default=UNSET, alias="CurrencyCode")
    """The currency in which the totalUpfrontPrice, LimitPrice, and totalHourlyPrice amounts are specified. At this
    time, the only supported currency is USD."""

    host_id_set: list[str] = Field(alias="HostIdSet")
    """The IDs of the Dedicated Hosts with which the reservation will be associated."""

    limit_price: Optional[str] = Field(default=UNSET, alias="LimitPrice")
    """The specified limit is checked against the total upfront cost of the reservation (calculated as the offering's
    upfront cost multiplied by the host count). If the total upfront cost is greater than the specified price limit, the
    request fails. This is used to ensure that the purchase does not exceed the expected upfront cost of the purchase.
    At this time, the only supported currency is USD. For example, to indicate a limit price of USD 100, specify
    100.00."""

    offering_id: str = Field(alias="OfferingId")
    """The ID of the offering."""

    tag_specifications: Optional[list[TagSpecification]] = Field(default=UNSET, alias="TagSpecifications")
    """The tags to apply to the Dedicated Host Reservation during purchase."""


class ActionPurchaseHostReservationRequestDict(TypedDict):
    action: Literal["PurchaseHostReservation"]
    version: Literal["2016-11-15"]
    client_token: NotRequired[str]
    currency_code: NotRequired[CurrencyCodeVariantVwvmsdOrStr]
    host_id_set: list[str]
    limit_price: NotRequired[str]
    offering_id: str
    tag_specifications: NotRequired[list[TagSpecificationDict]]
