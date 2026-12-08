from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StateEnabling(str, Enum):
    """The current state of Windows fast launch for the specified Windows AMI."""

    ENABLING = "enabling"
    ENABLING_FAILED = "enabling-failed"
    ENABLED = "enabled"
    ENABLED_FAILED = "enabled-failed"
    DISABLING = "disabling"
    DISABLING_FAILED = "disabling-failed"

    __str__ = str.__str__


StateEnablingOrStr: TypeAlias = Annotated[StateEnabling | str, open_enum_validator(StateEnabling)]
