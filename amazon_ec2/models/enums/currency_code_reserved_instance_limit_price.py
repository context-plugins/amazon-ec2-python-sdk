from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class CurrencyCodeReservedInstanceLimitPrice(str, Enum):
    """The currency in which the limitPrice amount is specified. At this time, the only supported currency is USD."""

    USD = "USD"

    __str__ = str.__str__


CurrencyCodeReservedInstanceLimitPriceOrStr: TypeAlias = Annotated[
    CurrencyCodeReservedInstanceLimitPrice | str, open_enum_validator(CurrencyCodeReservedInstanceLimitPrice)
]
