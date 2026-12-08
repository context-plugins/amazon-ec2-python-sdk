from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class EventTypeHistoryRecordEntry(str, Enum):
    """The event type."""

    INSTANCE_CHANGE = "instance-change"
    FLEET_CHANGE = "fleet-change"
    SERVICE_ERROR = "service-error"

    __str__ = str.__str__


EventTypeHistoryRecordEntryOrStr: TypeAlias = Annotated[
    EventTypeHistoryRecordEntry | str, open_enum_validator(EventTypeHistoryRecordEntry)
]
