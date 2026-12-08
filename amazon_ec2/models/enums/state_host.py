from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StateHost(str, Enum):
    """The Dedicated Host's state."""

    AVAILABLE = "available"
    UNDER_ASSESSMENT = "under-assessment"
    PERMANENT_FAILURE = "permanent-failure"
    RELEASED = "released"
    RELEASED_PERMANENT_FAILURE = "released-permanent-failure"
    PENDING = "pending"
    CONFIGURING = "configuring"

    __str__ = str.__str__


StateHostOrStr: TypeAlias = Annotated[StateHost | str, open_enum_validator(StateHost)]
