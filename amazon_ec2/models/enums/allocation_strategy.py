from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class AllocationStrategy(str, Enum):
    """The strategy that determines how to allocate the target Spot Instance capacity across the Spot Instance pools
    specified by the EC2 Fleet launch configuration. For more information, see Allocation strategies for Spot Instances
    in the Amazon EC2 User Guide. price-capacity-optimized (recommended) EC2 Fleet identifies the pools with the highest
    capacity availability for the number of instances that are launching. This means that we will request Spot Instances
    from the pools that we believe have the lowest chance of interruption in the near term. EC2 Fleet then requests Spot
    Instances from the lowe"""

    LOWEST_PRICE = "lowest-price"
    DIVERSIFIED = "diversified"
    CAPACITY_OPTIMIZED = "capacity-optimized"
    CAPACITY_OPTIMIZED_PRIORITIZED = "capacity-optimized-prioritized"
    PRICE_CAPACITY_OPTIMIZED = "price-capacity-optimized"

    __str__ = str.__str__


AllocationStrategyOrStr: TypeAlias = Annotated[AllocationStrategy | str, open_enum_validator(AllocationStrategy)]
