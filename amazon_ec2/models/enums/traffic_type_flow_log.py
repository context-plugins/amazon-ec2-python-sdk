from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class TrafficTypeFlowLog(str, Enum):
    """The type of traffic captured for the flow log."""

    ACCEPT = "ACCEPT"
    REJECT = "REJECT"
    ALL = "ALL"

    __str__ = str.__str__


TrafficTypeFlowLogOrStr: TypeAlias = Annotated[TrafficTypeFlowLog | str, open_enum_validator(TrafficTypeFlowLog)]
