from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class CurrencyCodeVariantEbcave(str, Enum):
    """The currency in which the totalUpfrontPrice and totalHourlyPrice amounts are specified. At this time, the only
    supported currency is USD."""

    USD = "USD"

    __str__ = str.__str__


CurrencyCodeVariantEbcaveOrStr: TypeAlias = Annotated[
    CurrencyCodeVariantEbcave | str, open_enum_validator(CurrencyCodeVariantEbcave)
]
