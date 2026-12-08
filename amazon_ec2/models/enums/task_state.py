from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class TaskState(str, Enum):
    """The state of the task."""

    SUCCESSFUL = "successful"
    FAILED = "failed"
    IN_PROGRESS = "in-progress"
    PENDING = "pending"

    __str__ = str.__str__


TaskStateOrStr: TypeAlias = Annotated[TaskState | str, open_enum_validator(TaskState)]
