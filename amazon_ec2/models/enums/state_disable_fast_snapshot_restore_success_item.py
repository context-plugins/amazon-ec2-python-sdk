from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StateDisableFastSnapshotRestoreSuccessItem(str, Enum):
    """The state of fast snapshot restores for the snapshot."""

    ENABLING = "enabling"
    OPTIMIZING = "optimizing"
    ENABLED = "enabled"
    DISABLING = "disabling"
    DISABLED = "disabled"

    __str__ = str.__str__


StateDisableFastSnapshotRestoreSuccessItemOrStr: TypeAlias = Annotated[
    StateDisableFastSnapshotRestoreSuccessItem | str, open_enum_validator(StateDisableFastSnapshotRestoreSuccessItem)
]
