from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StatusMoveAddressToVpcResult(str, Enum):
    """The status of the move of the IP address."""

    MOVE_IN_PROGRESS = "MoveInProgress"
    IN_VPC = "InVpc"
    IN_CLASSIC = "InClassic"

    __str__ = str.__str__


StatusMoveAddressToVpcResultOrStr: TypeAlias = Annotated[
    StatusMoveAddressToVpcResult | str, open_enum_validator(StatusMoveAddressToVpcResult)
]
