from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class CurrencyCodeReservedInstancesOffering(str, Enum):
    """The currency of the Reserved Instance offering you are purchasing. It's specified using ISO 4217 standard
    currency codes. At this time, the only supported currency is USD."""

    USD = "USD"

    __str__ = str.__str__


CurrencyCodeReservedInstancesOfferingOrStr: TypeAlias = Annotated[
    CurrencyCodeReservedInstancesOffering | str, open_enum_validator(CurrencyCodeReservedInstancesOffering)
]
