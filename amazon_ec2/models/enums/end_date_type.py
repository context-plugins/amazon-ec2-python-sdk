from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class EndDateType(str, Enum):
    """Indicates the way in which the Capacity Reservation ends. A Capacity Reservation can have one of the following
    end types: unlimited - The Capacity Reservation remains active until you explicitly cancel it. limited - The
    Capacity Reservation expires automatically at a specified date and time."""

    UNLIMITED = "unlimited"
    LIMITED = "limited"

    __str__ = str.__str__


EndDateTypeOrStr: TypeAlias = Annotated[EndDateType | str, open_enum_validator(EndDateType)]
