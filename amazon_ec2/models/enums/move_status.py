from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class MoveStatus(str, Enum):
    """The status of the Elastic IP address that's being moved or restored."""

    MOVING_TO_VPC = "movingToVpc"
    RESTORING_TO_CLASSIC = "restoringToClassic"

    __str__ = str.__str__


MoveStatusOrStr: TypeAlias = Annotated[MoveStatus | str, open_enum_validator(MoveStatus)]
