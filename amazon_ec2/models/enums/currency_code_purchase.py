from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class CurrencyCodePurchase(str, Enum):
    """The currency in which the UpfrontPrice and HourlyPrice amounts are specified. At this time, the only supported
    currency is USD."""

    USD = "USD"

    __str__ = str.__str__


CurrencyCodePurchaseOrStr: TypeAlias = Annotated[CurrencyCodePurchase | str, open_enum_validator(CurrencyCodePurchase)]
