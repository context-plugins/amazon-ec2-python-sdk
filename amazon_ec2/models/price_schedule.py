from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.currency_code_amazon_elastic_compute_cloud_reserved_instances_listing_api import (
    CurrencyCodeAmazonElasticComputeCloudReservedInstancesListingApiOrStr,
)


class PriceSchedule(SdkBaseModel):
    active: Optional[bool] = Field(default=UNSET, alias="Active")
    """The current price schedule, as determined by the term remaining for the Reserved Instance in the listing. A
    specific price schedule is always in effect, but only one price schedule can be active at any time. Take, for
    example, a Reserved Instance listing that has five months remaining in its term. When you specify price schedules
    for five months and two months, this means that schedule 1, covering the first three months of the remaining term,
    will be active during months 5, 4, and 3. Then schedule 2, covering the last two months of the term, will be active
    for months 2 and 1."""

    currency_code: Optional[CurrencyCodeAmazonElasticComputeCloudReservedInstancesListingApiOrStr] = Field(
        default=UNSET, alias="CurrencyCode"
    )
    """The currency for transacting the Reserved Instance resale. At this time, the only supported currency is USD."""

    price: Optional[float] = Field(default=UNSET, alias="Price")
    """The fixed price for the term."""

    term: Optional[int] = Field(default=UNSET, alias="Term")
    """The number of months remaining in the reservation. For example, 2 is the second to the last month before the
    capacity reservation expires."""


class PriceScheduleDict(TypedDict):
    active: NotRequired[bool]
    currency_code: NotRequired[CurrencyCodeAmazonElasticComputeCloudReservedInstancesListingApiOrStr]
    price: NotRequired[float]
    term: NotRequired[int]
