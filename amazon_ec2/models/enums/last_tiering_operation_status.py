from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class LastTieringOperationStatus(str, Enum):
    """The status of the last archive or restore process."""

    ARCHIVAL_IN_PROGRESS = "archival-in-progress"
    ARCHIVAL_COMPLETED = "archival-completed"
    ARCHIVAL_FAILED = "archival-failed"
    TEMPORARY_RESTORE_IN_PROGRESS = "temporary-restore-in-progress"
    TEMPORARY_RESTORE_COMPLETED = "temporary-restore-completed"
    TEMPORARY_RESTORE_FAILED = "temporary-restore-failed"
    PERMANENT_RESTORE_IN_PROGRESS = "permanent-restore-in-progress"
    PERMANENT_RESTORE_COMPLETED = "permanent-restore-completed"
    PERMANENT_RESTORE_FAILED = "permanent-restore-failed"

    __str__ = str.__str__


LastTieringOperationStatusOrStr: TypeAlias = Annotated[
    LastTieringOperationStatus | str, open_enum_validator(LastTieringOperationStatus)
]
