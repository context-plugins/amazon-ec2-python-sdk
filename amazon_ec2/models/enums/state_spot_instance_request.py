from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StateSpotInstanceRequest(str, Enum):
    """The state of the Spot Instance request. Spot request status information helps track your Spot Instance requests.
    For more information, see Spot request status in the Amazon EC2 User Guide."""

    OPEN = "open"
    ACTIVE = "active"
    CLOSED = "closed"
    CANCELLED = "cancelled"
    FAILED = "failed"
    DISABLED = "disabled"

    __str__ = str.__str__


StateSpotInstanceRequestOrStr: TypeAlias = Annotated[
    StateSpotInstanceRequest | str, open_enum_validator(StateSpotInstanceRequest)
]
