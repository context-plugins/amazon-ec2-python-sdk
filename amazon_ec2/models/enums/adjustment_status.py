from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class AdjustmentStatus(str, Enum):
    """The status of the most recent modification to the Capacity Reservation. A Capacity Reservation can have one of
    the following adjustment statuses: requested - The modification was requested and is being processed. applied - The
    modification was applied to the Capacity Reservation. rejected - The modification was not applied and the Capacity
    Reservation keeps its existing configuration. This field is not returned if the Capacity Reservation has never been
    modified."""

    REQUESTED = "requested"
    APPLIED = "applied"
    REJECTED = "rejected"

    __str__ = str.__str__


AdjustmentStatusOrStr: TypeAlias = Annotated[AdjustmentStatus | str, open_enum_validator(AdjustmentStatus)]
