from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class QuoteState(str, Enum):
    """The state of the cancellation quote. Possible values include pending, active, and expired."""

    PENDING = "pending"
    ACTIVE = "active"
    EXPIRED = "expired"

    __str__ = str.__str__


QuoteStateOrStr: TypeAlias = Annotated[QuoteState | str, open_enum_validator(QuoteState)]
