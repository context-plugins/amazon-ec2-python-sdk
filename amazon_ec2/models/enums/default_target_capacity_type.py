from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class DefaultTargetCapacityType(str, Enum):
    """The default target capacity type."""

    SPOT = "spot"
    ON_DEMAND = "on-demand"
    CAPACITY_BLOCK = "capacity-block"
    RESERVED_CAPACITY = "reserved-capacity"

    __str__ = str.__str__


DefaultTargetCapacityTypeOrStr: TypeAlias = Annotated[
    DefaultTargetCapacityType | str, open_enum_validator(DefaultTargetCapacityType)
]
