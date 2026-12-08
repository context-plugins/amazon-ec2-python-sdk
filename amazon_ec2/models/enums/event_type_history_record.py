from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class EventTypeHistoryRecord(str, Enum):
    """The event type. error - An error with the Spot Fleet request. fleetRequestChange - A change in the status or
    configuration of the Spot Fleet request. instanceChange - An instance was launched or terminated. Information - An
    informational event."""

    INSTANCE_CHANGE = "instanceChange"
    FLEET_REQUEST_CHANGE = "fleetRequestChange"
    ERROR = "error"
    INFORMATION = "information"

    __str__ = str.__str__


EventTypeHistoryRecordOrStr: TypeAlias = Annotated[
    EventTypeHistoryRecord | str, open_enum_validator(EventTypeHistoryRecord)
]
