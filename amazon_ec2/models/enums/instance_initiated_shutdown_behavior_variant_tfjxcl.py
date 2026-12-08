from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class InstanceInitiatedShutdownBehaviorVariantTfjxcl(str, Enum):
    """Indicates whether an instance stops or terminates when you initiate shutdown from the instance (using the
    operating system command for system shutdown). Default: stop"""

    STOP = "stop"
    TERMINATE = "terminate"

    __str__ = str.__str__


InstanceInitiatedShutdownBehaviorVariantTfjxclOrStr: TypeAlias = Annotated[
    InstanceInitiatedShutdownBehaviorVariantTfjxcl | str,
    open_enum_validator(InstanceInitiatedShutdownBehaviorVariantTfjxcl),
]
