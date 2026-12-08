from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class AllocationStrategyAmazonElasticComputeCloudOperationsApi(str, Enum):
    """The strategy that determines how to allocate the target Spot Instance capacity across the Spot Instance pools
    specified by the Spot Fleet launch configuration. For more information, see Allocation strategies for Spot Instances
    in the Amazon EC2 User Guide. priceCapacityOptimized (recommended) Spot Fleet identifies the pools with the highest
    capacity availability for the number of instances that are launching. This means that we will request Spot Instances
    from the pools that we believe have the lowest chance of interruption in the near term. Spot Fleet then requests
    Spot Instances from the low"""

    LOWEST_PRICE = "lowestPrice"
    DIVERSIFIED = "diversified"
    CAPACITY_OPTIMIZED = "capacityOptimized"
    CAPACITY_OPTIMIZED_PRIORITIZED = "capacityOptimizedPrioritized"
    PRICE_CAPACITY_OPTIMIZED = "priceCapacityOptimized"

    __str__ = str.__str__


AllocationStrategyAmazonElasticComputeCloudOperationsApiOrStr: TypeAlias = Annotated[
    AllocationStrategyAmazonElasticComputeCloudOperationsApi | str,
    open_enum_validator(AllocationStrategyAmazonElasticComputeCloudOperationsApi),
]
