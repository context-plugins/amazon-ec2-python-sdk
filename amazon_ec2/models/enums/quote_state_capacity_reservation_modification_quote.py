from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class QuoteStateCapacityReservationModificationQuote(str, Enum):
    """The state of the modification quote itself. Possible values are: active - The quote can still be used. expired -
    The quote can no longer be used. A quote becomes expired at its expirationTime."""

    ACTIVE = "active"
    EXPIRED = "expired"

    __str__ = str.__str__


QuoteStateCapacityReservationModificationQuoteOrStr: TypeAlias = Annotated[
    QuoteStateCapacityReservationModificationQuote | str,
    open_enum_validator(QuoteStateCapacityReservationModificationQuote),
]
