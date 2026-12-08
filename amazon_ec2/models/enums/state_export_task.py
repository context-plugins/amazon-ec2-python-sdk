from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StateExportTask(str, Enum):
    """The state of the export task."""

    ACTIVE = "active"
    CANCELLING = "cancelling"
    CANCELLED = "cancelled"
    COMPLETED = "completed"

    __str__ = str.__str__


StateExportTaskOrStr: TypeAlias = Annotated[StateExportTask | str, open_enum_validator(StateExportTask)]
