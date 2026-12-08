from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class CurrencyCodeHostReservation(str, Enum):
    """The currency in which the upfrontPrice and hourlyPrice amounts are specified. At this time, the only supported
    currency is USD."""

    USD = "USD"

    __str__ = str.__str__


CurrencyCodeHostReservationOrStr: TypeAlias = Annotated[
    CurrencyCodeHostReservation | str, open_enum_validator(CurrencyCodeHostReservation)
]
