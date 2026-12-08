from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StateSnapshot(str, Enum):
    """The snapshot state."""

    PENDING = "pending"
    COMPLETED = "completed"
    ERROR = "error"
    RECOVERABLE = "recoverable"
    RECOVERING = "recovering"

    __str__ = str.__str__


StateSnapshotOrStr: TypeAlias = Annotated[StateSnapshot | str, open_enum_validator(StateSnapshot)]
