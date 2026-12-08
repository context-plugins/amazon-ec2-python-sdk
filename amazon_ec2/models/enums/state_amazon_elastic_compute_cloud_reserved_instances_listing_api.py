from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StateAmazonElasticComputeCloudReservedInstancesListingApi(str, Enum):
    """The states of the listed Reserved Instances."""

    AVAILABLE = "available"
    SOLD = "sold"
    CANCELLED = "cancelled"
    PENDING = "pending"

    __str__ = str.__str__


StateAmazonElasticComputeCloudReservedInstancesListingApiOrStr: TypeAlias = Annotated[
    StateAmazonElasticComputeCloudReservedInstancesListingApi | str,
    open_enum_validator(StateAmazonElasticComputeCloudReservedInstancesListingApi),
]
