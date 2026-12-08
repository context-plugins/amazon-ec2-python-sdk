from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class CurrencyCodeReservedInstances(str, Enum):
    """The currency of the Reserved Instance. It's specified using ISO 4217 standard currency codes. At this time, the
    only supported currency is USD."""

    USD = "USD"

    __str__ = str.__str__


CurrencyCodeReservedInstancesOrStr: TypeAlias = Annotated[
    CurrencyCodeReservedInstances | str, open_enum_validator(CurrencyCodeReservedInstances)
]
