from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class InterruptionTypeCreateInterruptibleCapacityReservationAllocationResult(str, Enum):
    """The type of interruption applied to the interruptible reservation."""

    ADHOC = "adhoc"

    __str__ = str.__str__


InterruptionTypeCreateInterruptibleCapacityReservationAllocationResultOrStr: TypeAlias = Annotated[
    InterruptionTypeCreateInterruptibleCapacityReservationAllocationResult | str,
    open_enum_validator(InterruptionTypeCreateInterruptibleCapacityReservationAllocationResult),
]
