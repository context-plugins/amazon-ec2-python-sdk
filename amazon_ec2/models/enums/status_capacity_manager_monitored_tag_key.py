from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StatusCapacityManagerMonitoredTagKey(str, Enum):
    """The current status of the monitored tag key. Valid values are activating, activated, deactivating, and
    suspended."""

    ACTIVATING = "activating"
    ACTIVATED = "activated"
    DEACTIVATING = "deactivating"
    SUSPENDED = "suspended"

    __str__ = str.__str__


StatusCapacityManagerMonitoredTagKeyOrStr: TypeAlias = Annotated[
    StatusCapacityManagerMonitoredTagKey | str, open_enum_validator(StatusCapacityManagerMonitoredTagKey)
]
