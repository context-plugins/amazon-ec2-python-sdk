from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StatusRestoreAddressToClassicResult(str, Enum):
    """The move status for the IP address."""

    MOVE_IN_PROGRESS = "MoveInProgress"
    IN_VPC = "InVpc"
    IN_CLASSIC = "InClassic"

    __str__ = str.__str__


StatusRestoreAddressToClassicResultOrStr: TypeAlias = Annotated[
    StatusRestoreAddressToClassicResult | str, open_enum_validator(StatusRestoreAddressToClassicResult)
]
