from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StateCancelledSpotInstanceRequest(str, Enum):
    """The state of the Spot Instance request."""

    ACTIVE = "active"
    OPEN = "open"
    CLOSED = "closed"
    CANCELLED = "cancelled"
    COMPLETED = "completed"

    __str__ = str.__str__


StateCancelledSpotInstanceRequestOrStr: TypeAlias = Annotated[
    StateCancelledSpotInstanceRequest | str, open_enum_validator(StateCancelledSpotInstanceRequest)
]
