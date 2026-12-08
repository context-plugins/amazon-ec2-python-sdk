from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StateBundleTask(str, Enum):
    """The state of the task."""

    PENDING = "pending"
    WAITING_FOR_SHUTDOWN = "waiting-for-shutdown"
    BUNDLING = "bundling"
    STORING = "storing"
    CANCELLING = "cancelling"
    COMPLETE = "complete"
    FAILED = "failed"

    __str__ = str.__str__


StateBundleTaskOrStr: TypeAlias = Annotated[StateBundleTask | str, open_enum_validator(StateBundleTask)]
