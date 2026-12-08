from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.currency_code_amazon_elastic_compute_cloud_reserved_instances_listing_api import (
    CurrencyCodeAmazonElasticComputeCloudReservedInstancesListingApiOrStr,
)


class PriceScheduleSpecification(SdkBaseModel):
    term: Optional[int] = Field(default=UNSET, alias="Term")
    """The number of months remaining in the reservation. For example, 2 is the second to the last month before the
    capacity reservation expires."""

    price: Optional[float] = Field(default=UNSET, alias="Price")
    """The fixed price for the term."""

    currency_code: Optional[CurrencyCodeAmazonElasticComputeCloudReservedInstancesListingApiOrStr] = Field(
        default=UNSET, alias="CurrencyCode"
    )
    """The currency for transacting the Reserved Instance resale. At this time, the only supported currency is USD."""


class PriceScheduleSpecificationDict(TypedDict):
    term: NotRequired[int]
    price: NotRequired[float]
    currency_code: NotRequired[CurrencyCodeAmazonElasticComputeCloudReservedInstancesListingApiOrStr]
