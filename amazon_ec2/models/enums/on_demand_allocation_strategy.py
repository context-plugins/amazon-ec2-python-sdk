from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class OnDemandAllocationStrategy(str, Enum):
    """The order of the launch template overrides to use in fulfilling On-Demand capacity. If you specify lowestPrice,
    Spot Fleet uses price to determine the order, launching the lowest price first. If you specify prioritized, Spot
    Fleet uses the priority that you assign to each Spot Fleet launch template override, launching the highest priority
    first. If you do not specify a value, Spot Fleet defaults to lowestPrice."""

    LOWEST_PRICE = "lowestPrice"
    PRIORITIZED = "prioritized"

    __str__ = str.__str__


OnDemandAllocationStrategyOrStr: TypeAlias = Annotated[
    OnDemandAllocationStrategy | str, open_enum_validator(OnDemandAllocationStrategy)
]
