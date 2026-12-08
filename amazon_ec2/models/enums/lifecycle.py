from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class Lifecycle(str, Enum):
    """Indicates if the instance that could not be launched was a Spot, On-Demand, Capacity Block for ML, or
    interruptible Capacity Reservation instance. If you are using ReservedCapacityOptions with
    on-demand-capacity-reservation in the ReservationTypes list, the value can also be
    on-demand-capacity-reservation."""

    SPOT = "spot"
    ON_DEMAND = "on-demand"
    INTERRUPTIBLE_CAPACITY_RESERVATION = "interruptible-capacity-reservation"
    CAPACITY_BLOCK = "capacity-block"

    __str__ = str.__str__


LifecycleOrStr: TypeAlias = Annotated[Lifecycle | str, open_enum_validator(Lifecycle)]
