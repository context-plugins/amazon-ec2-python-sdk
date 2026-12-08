from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class InstanceMatchCriteriaCreateCapacityReservationFleetResult(str, Enum):
    """The instance matching criteria for the Capacity Reservation Fleet."""

    OPEN = "open"

    __str__ = str.__str__


InstanceMatchCriteriaCreateCapacityReservationFleetResultOrStr: TypeAlias = Annotated[
    InstanceMatchCriteriaCreateCapacityReservationFleetResult | str,
    open_enum_validator(InstanceMatchCriteriaCreateCapacityReservationFleetResult),
]
