from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class EndDateTypeVariantGeceun(str, Enum):
    """Indicates the way in which the Capacity Reservation ends. A Capacity Reservation can have one of the following
    end types: unlimited - The Capacity Reservation remains active until you explicitly cancel it. Do not provide an
    EndDate value if EndDateType is unlimited. limited - The Capacity Reservation expires automatically at a specified
    date and time. You must provide an EndDate value if EndDateType is limited."""

    UNLIMITED = "unlimited"
    LIMITED = "limited"

    __str__ = str.__str__


EndDateTypeVariantGeceunOrStr: TypeAlias = Annotated[
    EndDateTypeVariantGeceun | str, open_enum_validator(EndDateTypeVariantGeceun)
]
