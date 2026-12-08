from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class CodeInstanceStatusEvent(str, Enum):
    """The event code."""

    INSTANCE_REBOOT = "instance-reboot"
    SYSTEM_REBOOT = "system-reboot"
    SYSTEM_MAINTENANCE = "system-maintenance"
    INSTANCE_RETIREMENT = "instance-retirement"
    INSTANCE_STOP = "instance-stop"

    __str__ = str.__str__


CodeInstanceStatusEventOrStr: TypeAlias = Annotated[
    CodeInstanceStatusEvent | str, open_enum_validator(CodeInstanceStatusEvent)
]
