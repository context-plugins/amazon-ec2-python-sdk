from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class AllocationStrategyPrioritizedWithoutLowestprice(str, Enum):
    """The strategy that determines the order in which EC2 Fleet launches instances across the reservation types that
    you specify. The only supported value is prioritized, which launches instances in the priority order that you
    specify in your launch template overrides. If you don't specify an allocation strategy, instances are launched in a
    random order."""

    PRIORITIZED = "prioritized"

    __str__ = str.__str__


AllocationStrategyPrioritizedWithoutLowestpriceOrStr: TypeAlias = Annotated[
    AllocationStrategyPrioritizedWithoutLowestprice | str,
    open_enum_validator(AllocationStrategyPrioritizedWithoutLowestprice),
]
