from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class CurrencyCodeAmazonElasticComputeCloudReservedInstancesListingApi(str, Enum):
    """The currency for transacting the Reserved Instance resale. At this time, the only supported currency is USD."""

    USD = "USD"

    __str__ = str.__str__


CurrencyCodeAmazonElasticComputeCloudReservedInstancesListingApiOrStr: TypeAlias = Annotated[
    CurrencyCodeAmazonElasticComputeCloudReservedInstancesListingApi | str,
    open_enum_validator(CurrencyCodeAmazonElasticComputeCloudReservedInstancesListingApi),
]
