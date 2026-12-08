from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class LifecycleVariantNealkj(str, Enum):
    """Indicates if the instance that was launched is a Spot, On-Demand, Capacity Block for ML, or interruptible
    Capacity Reservation instance."""

    SPOT = "spot"
    ON_DEMAND = "on-demand"
    INTERRUPTIBLE_CAPACITY_RESERVATION = "interruptible-capacity-reservation"
    CAPACITY_BLOCK = "capacity-block"

    __str__ = str.__str__


LifecycleVariantNealkjOrStr: TypeAlias = Annotated[
    LifecycleVariantNealkj | str, open_enum_validator(LifecycleVariantNealkj)
]
