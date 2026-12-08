from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class FleetState(str, Enum):
    """The state of the EC2 Fleet."""

    SUBMITTED = "submitted"
    ACTIVE = "active"
    DELETED = "deleted"
    FAILED = "failed"
    DELETED_RUNNING = "deleted_running"
    DELETED_TERMINATING = "deleted_terminating"
    MODIFYING = "modifying"

    __str__ = str.__str__


FleetStateOrStr: TypeAlias = Annotated[FleetState | str, open_enum_validator(FleetState)]
