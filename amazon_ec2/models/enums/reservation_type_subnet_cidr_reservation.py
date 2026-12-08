from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class ReservationTypeSubnetCidrReservation(str, Enum):
    """The type of reservation."""

    PREFIX = "prefix"
    EXPLICIT = "explicit"

    __str__ = str.__str__


ReservationTypeSubnetCidrReservationOrStr: TypeAlias = Annotated[
    ReservationTypeSubnetCidrReservation | str, open_enum_validator(ReservationTypeSubnetCidrReservation)
]
