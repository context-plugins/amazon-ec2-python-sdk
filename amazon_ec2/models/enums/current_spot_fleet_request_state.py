from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class CurrentSpotFleetRequestState(str, Enum):
    """The current state of the Spot Fleet request."""

    SUBMITTED = "submitted"
    ACTIVE = "active"
    CANCELLED = "cancelled"
    FAILED = "failed"
    CANCELLED_RUNNING = "cancelled_running"
    CANCELLED_TERMINATING = "cancelled_terminating"
    MODIFYING = "modifying"

    __str__ = str.__str__


CurrentSpotFleetRequestStateOrStr: TypeAlias = Annotated[
    CurrentSpotFleetRequestState | str, open_enum_validator(CurrentSpotFleetRequestState)
]
