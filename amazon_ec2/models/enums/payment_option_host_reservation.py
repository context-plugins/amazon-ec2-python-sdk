from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class PaymentOptionHostReservation(str, Enum):
    """The payment option selected for this reservation."""

    ALL_UPFRONT = "AllUpfront"
    PARTIAL_UPFRONT = "PartialUpfront"
    NO_UPFRONT = "NoUpfront"

    __str__ = str.__str__


PaymentOptionHostReservationOrStr: TypeAlias = Annotated[
    PaymentOptionHostReservation | str, open_enum_validator(PaymentOptionHostReservation)
]
