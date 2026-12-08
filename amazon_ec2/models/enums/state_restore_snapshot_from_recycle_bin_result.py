from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StateRestoreSnapshotFromRecycleBinResult(str, Enum):
    """The state of the snapshot."""

    PENDING = "pending"
    COMPLETED = "completed"
    ERROR = "error"
    RECOVERABLE = "recoverable"
    RECOVERING = "recovering"

    __str__ = str.__str__


StateRestoreSnapshotFromRecycleBinResultOrStr: TypeAlias = Annotated[
    StateRestoreSnapshotFromRecycleBinResult | str, open_enum_validator(StateRestoreSnapshotFromRecycleBinResult)
]
