from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class TenancyCapacityReservation(str, Enum):
    """Indicates the tenancy of the Capacity Reservation. A Capacity Reservation can have one of the following tenancy
    settings: default - The Capacity Reservation is created on hardware that is shared with other Amazon Web Services
    accounts. dedicated - The Capacity Reservation is created on single-tenant hardware that is dedicated to a single
    Amazon Web Services account."""

    DEFAULT = "default"
    DEDICATED = "dedicated"

    __str__ = str.__str__


TenancyCapacityReservationOrStr: TypeAlias = Annotated[
    TenancyCapacityReservation | str, open_enum_validator(TenancyCapacityReservation)
]
