from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class VolumeStatusAction(SdkBaseModel):
    code: Optional[str] = Field(default=UNSET, alias="Code")
    """The code identifying the operation, for example, enable-volume-io."""

    description: Optional[str] = Field(default=UNSET, alias="Description")
    """A description of the operation."""

    event_id: Optional[str] = Field(default=UNSET, alias="EventId")
    """The ID of the event associated with this operation."""

    event_type: Optional[str] = Field(default=UNSET, alias="EventType")
    """The event type associated with this operation."""


class VolumeStatusActionDict(TypedDict):
    code: NotRequired[str]
    description: NotRequired[str]
    event_id: NotRequired[str]
    event_type: NotRequired[str]
