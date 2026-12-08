from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class CurrencyCode(str, Enum):
    """The currency of the offering."""

    USD = "USD"

    __str__ = str.__str__


CurrencyCodeOrStr: TypeAlias = Annotated[CurrencyCode | str, open_enum_validator(CurrencyCode)]
