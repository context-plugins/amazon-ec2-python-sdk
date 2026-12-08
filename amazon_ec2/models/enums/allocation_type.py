from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class AllocationType(str, Enum):
    """The usage type. used indicates that the instance capacity is in use by instances that are running in the Capacity
    Reservation."""

    USED = "used"
    FUTURE = "future"
    CANCELLING = "cancelling"

    __str__ = str.__str__


AllocationTypeOrStr: TypeAlias = Annotated[AllocationType | str, open_enum_validator(AllocationType)]
