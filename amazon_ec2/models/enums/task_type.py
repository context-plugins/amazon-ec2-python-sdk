from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class TaskType(str, Enum):
    """The type of task."""

    SIP_MODIFICATION = "sip-modification"
    VOLUME_OWNERSHIP_DELEGATION = "volume-ownership-delegation"

    __str__ = str.__str__


TaskTypeOrStr: TypeAlias = Annotated[TaskType | str, open_enum_validator(TaskType)]
