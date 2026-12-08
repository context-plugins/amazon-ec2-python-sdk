from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class PaymentOption(str, Enum):
    """The available payment option."""

    ALL_UPFRONT = "AllUpfront"
    PARTIAL_UPFRONT = "PartialUpfront"
    NO_UPFRONT = "NoUpfront"

    __str__ = str.__str__


PaymentOptionOrStr: TypeAlias = Annotated[PaymentOption | str, open_enum_validator(PaymentOption)]
