from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class InstanceInterruptionBehavior(str, Enum):
    """The behavior when a Spot Instance is interrupted. Default: terminate"""

    HIBERNATE = "hibernate"
    STOP = "stop"
    TERMINATE = "terminate"

    __str__ = str.__str__


InstanceInterruptionBehaviorOrStr: TypeAlias = Annotated[
    InstanceInterruptionBehavior | str, open_enum_validator(InstanceInterruptionBehavior)
]
