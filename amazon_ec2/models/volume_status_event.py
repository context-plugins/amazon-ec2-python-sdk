from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel


class VolumeStatusEvent(SdkBaseModel):
    description: Optional[str] = Field(default=UNSET, alias="Description")
    """A description of the event."""

    event_id: Optional[str] = Field(default=UNSET, alias="EventId")
    """The ID of this event."""

    event_type: Optional[str] = Field(default=UNSET, alias="EventType")
    """The type of this event."""

    not_after: Optional[RFC3339DateTime] = Field(default=UNSET, alias="NotAfter")
    """The latest end time of the event."""

    not_before: Optional[RFC3339DateTime] = Field(default=UNSET, alias="NotBefore")
    """The earliest start time of the event."""

    instance_id: Optional[str] = Field(default=UNSET, alias="InstanceId")
    """The ID of the instance associated with the event."""


class VolumeStatusEventDict(TypedDict):
    description: NotRequired[str]
    event_id: NotRequired[str]
    event_type: NotRequired[str]
    not_after: NotRequired[RFC3339DateTime]
    not_before: NotRequired[RFC3339DateTime]
    instance_id: NotRequired[str]
