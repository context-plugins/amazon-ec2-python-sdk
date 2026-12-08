from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class Status(str, Enum):
    """The current status of the allocation (updating during reclamation, active when complete)."""

    PENDING = "pending"
    ACTIVE = "active"
    UPDATING = "updating"
    CANCELING = "canceling"
    CANCELED = "canceled"
    FAILED = "failed"

    __str__ = str.__str__


StatusOrStr: TypeAlias = Annotated[Status | str, open_enum_validator(Status)]
