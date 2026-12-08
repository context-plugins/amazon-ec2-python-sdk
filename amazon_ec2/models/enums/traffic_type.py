from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class TrafficType(str, Enum):
    """The type of traffic to monitor (accepted traffic, rejected traffic, or all traffic). This parameter is not
    supported for transit gateway or Cloud WAN resource types. It is required for the other resource types."""

    ACCEPT = "ACCEPT"
    REJECT = "REJECT"
    ALL = "ALL"

    __str__ = str.__str__


TrafficTypeOrStr: TypeAlias = Annotated[TrafficType | str, open_enum_validator(TrafficType)]
