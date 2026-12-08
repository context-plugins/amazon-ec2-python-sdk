from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StatusPending(str, Enum):
    """The current status of the allocation (updating during reclamation, active when complete)."""

    PENDING = "pending"
    ACTIVE = "active"
    UPDATING = "updating"
    CANCELING = "canceling"
    CANCELED = "canceled"
    FAILED = "failed"

    __str__ = str.__str__


StatusPendingOrStr: TypeAlias = Annotated[StatusPending | str, open_enum_validator(StatusPending)]
