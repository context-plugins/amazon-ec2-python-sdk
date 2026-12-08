from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class AllocationStrategyPrioritized(str, Enum):
    """The strategy that determines the order of the launch template overrides to use in fulfilling On-Demand capacity.
    lowest-price - EC2 Fleet uses price to determine the order, launching the lowest price first. prioritized - EC2
    Fleet uses the priority that you assigned to each launch template override, launching the highest priority first.
    Default: lowest-price"""

    LOWEST_PRICE = "lowest-price"
    PRIORITIZED = "prioritized"

    __str__ = str.__str__


AllocationStrategyPrioritizedOrStr: TypeAlias = Annotated[
    AllocationStrategyPrioritized | str, open_enum_validator(AllocationStrategyPrioritized)
]
