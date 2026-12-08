from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class InstanceLifecycle(str, Enum):
    """Indicates whether this is a Spot Instance or a Scheduled Instance."""

    SPOT = "spot"
    SCHEDULED = "scheduled"
    CAPACITY_BLOCK = "capacity-block"
    INTERRUPTIBLE_CAPACITY_RESERVATION = "interruptible-capacity-reservation"

    __str__ = str.__str__


InstanceLifecycleOrStr: TypeAlias = Annotated[InstanceLifecycle | str, open_enum_validator(InstanceLifecycle)]
