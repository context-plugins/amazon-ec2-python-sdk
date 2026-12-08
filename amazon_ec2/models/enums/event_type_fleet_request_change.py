from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class EventTypeFleetRequestChange(str, Enum):
    """The type of events to describe. By default, all events are described."""

    INSTANCE_CHANGE = "instanceChange"
    FLEET_REQUEST_CHANGE = "fleetRequestChange"
    ERROR = "error"
    INFORMATION = "information"

    __str__ = str.__str__


EventTypeFleetRequestChangeOrStr: TypeAlias = Annotated[
    EventTypeFleetRequestChange | str, open_enum_validator(EventTypeFleetRequestChange)
]
