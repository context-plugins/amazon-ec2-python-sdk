from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StatusAmazonElasticComputeCloudReservedInstancesListingApi(str, Enum):
    """The status of the Reserved Instance listing."""

    ACTIVE = "active"
    PENDING = "pending"
    CANCELLED = "cancelled"
    CLOSED = "closed"

    __str__ = str.__str__


StatusAmazonElasticComputeCloudReservedInstancesListingApiOrStr: TypeAlias = Annotated[
    StatusAmazonElasticComputeCloudReservedInstancesListingApi | str,
    open_enum_validator(StatusAmazonElasticComputeCloudReservedInstancesListingApi),
]
