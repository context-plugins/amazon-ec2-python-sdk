from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class InterruptionTypeUpdateInterruptibleCapacityReservationAllocationResult(str, Enum):
    """The interruption type for the interruptible reservation."""

    ADHOC = "adhoc"

    __str__ = str.__str__


InterruptionTypeUpdateInterruptibleCapacityReservationAllocationResultOrStr: TypeAlias = Annotated[
    InterruptionTypeUpdateInterruptibleCapacityReservationAllocationResult | str,
    open_enum_validator(InterruptionTypeUpdateInterruptibleCapacityReservationAllocationResult),
]
