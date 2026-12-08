from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class AdjustmentStatusModifyCapacityReservationResult(str, Enum):
    """The status of the requested modification. For a description of each possible value, see the adjustmentStatus
    field of the CapacityReservation data type."""

    REQUESTED = "requested"
    APPLIED = "applied"
    REJECTED = "rejected"

    __str__ = str.__str__


AdjustmentStatusModifyCapacityReservationResultOrStr: TypeAlias = Annotated[
    AdjustmentStatusModifyCapacityReservationResult | str,
    open_enum_validator(AdjustmentStatusModifyCapacityReservationResult),
]
