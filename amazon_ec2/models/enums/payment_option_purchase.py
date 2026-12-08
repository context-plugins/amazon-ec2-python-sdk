from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class PaymentOptionPurchase(str, Enum):
    """The payment option for the reservation."""

    ALL_UPFRONT = "AllUpfront"
    PARTIAL_UPFRONT = "PartialUpfront"
    NO_UPFRONT = "NoUpfront"

    __str__ = str.__str__


PaymentOptionPurchaseOrStr: TypeAlias = Annotated[
    PaymentOptionPurchase | str, open_enum_validator(PaymentOptionPurchase)
]
