from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel


class ModifyInstanceEventStartTimeRequest(SdkBaseModel):
    dry_run: Optional[bool] = Field(default=UNSET, alias="DryRun")
    """Checks whether you have the required permissions for the operation, without actually making the request, and
    provides an error response. If you have the required permissions, the error response is DryRunOperation. Otherwise,
    it is UnauthorizedOperation."""

    instance_id: str = Field(alias="InstanceId")
    """The ID of the instance with the scheduled event."""

    instance_event_id: str = Field(alias="InstanceEventId")
    """The ID of the event whose date and time you are modifying."""

    not_before: RFC3339DateTime = Field(alias="NotBefore")
    """The new date and time when the event will take place."""


class ModifyInstanceEventStartTimeRequestDict(TypedDict):
    dry_run: NotRequired[bool]
    instance_id: str
    instance_event_id: str
    not_before: RFC3339DateTime
