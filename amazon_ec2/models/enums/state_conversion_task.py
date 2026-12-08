from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StateConversionTask(str, Enum):
    """The state of the conversion task."""

    ACTIVE = "active"
    CANCELLING = "cancelling"
    CANCELLED = "cancelled"
    COMPLETED = "completed"

    __str__ = str.__str__


StateConversionTaskOrStr: TypeAlias = Annotated[StateConversionTask | str, open_enum_validator(StateConversionTask)]
