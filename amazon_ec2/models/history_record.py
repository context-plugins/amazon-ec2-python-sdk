from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .enums.event_type_history_record import EventTypeHistoryRecordOrStr
from .event_information import EventInformation, EventInformationDict


class HistoryRecord(SdkBaseModel):
    event_information: Optional[EventInformation] = Field(default=UNSET, alias="EventInformation")
    event_type: Optional[EventTypeHistoryRecordOrStr] = Field(default=UNSET, alias="EventType")
    """The event type. error - An error with the Spot Fleet request. fleetRequestChange - A change in the status or
    configuration of the Spot Fleet request. instanceChange - An instance was launched or terminated. Information - An
    informational event."""

    timestamp: Optional[RFC3339DateTime] = Field(default=UNSET, alias="Timestamp")
    """The date and time of the event, in UTC format (for example, YYYY-MM-DDTHH:MM:SSZ)."""


class HistoryRecordDict(TypedDict):
    event_information: NotRequired[EventInformationDict]
    event_type: NotRequired[EventTypeHistoryRecordOrStr]
    timestamp: NotRequired[RFC3339DateTime]
