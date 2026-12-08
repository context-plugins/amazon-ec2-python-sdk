from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .enums.event_type_history_record_entry import EventTypeHistoryRecordEntryOrStr
from .event_information import EventInformation, EventInformationDict


class HistoryRecordEntry(SdkBaseModel):
    event_information: Optional[EventInformation] = Field(default=UNSET, alias="EventInformation")
    event_type: Optional[EventTypeHistoryRecordEntryOrStr] = Field(default=UNSET, alias="EventType")
    """The event type."""

    timestamp: Optional[RFC3339DateTime] = Field(default=UNSET, alias="Timestamp")
    """The date and time of the event, in UTC format (for example, YYYY-MM-DDTHH:MM:SSZ)."""


class HistoryRecordEntryDict(TypedDict):
    event_information: NotRequired[EventInformationDict]
    event_type: NotRequired[EventTypeHistoryRecordEntryOrStr]
    timestamp: NotRequired[RFC3339DateTime]
