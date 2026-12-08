from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class InstanceInitiatedShutdownBehavior(str, Enum):
    """Indicates whether an instance stops or terminates when you initiate shutdown from the instance (using the
    operating system command for system shutdown)."""

    STOP = "stop"
    TERMINATE = "terminate"

    __str__ = str.__str__


InstanceInitiatedShutdownBehaviorOrStr: TypeAlias = Annotated[
    InstanceInitiatedShutdownBehavior | str, open_enum_validator(InstanceInitiatedShutdownBehavior)
]
