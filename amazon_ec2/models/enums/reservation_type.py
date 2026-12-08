from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class ReservationType(str, Enum):
    """The type of Capacity Reservation."""

    DEFAULT = "default"
    CAPACITY_BLOCK = "capacity-block"

    __str__ = str.__str__


ReservationTypeOrStr: TypeAlias = Annotated[ReservationType | str, open_enum_validator(ReservationType)]
