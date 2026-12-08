from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class DeleteInstanceEventWindowRequest(SdkBaseModel):
    dry_run: Optional[bool] = Field(default=UNSET, alias="DryRun")
    """Checks whether you have the required permissions for the action, without actually making the request, and
    provides an error response. If you have the required permissions, the error response is DryRunOperation. Otherwise,
    it is UnauthorizedOperation."""

    force_delete: Optional[bool] = Field(default=UNSET, alias="ForceDelete")
    """Specify true to force delete the event window. Use the force delete parameter if the event window is currently
    associated with targets."""

    instance_event_window_id: str = Field(alias="InstanceEventWindowId")
    """The ID of the event window."""


class DeleteInstanceEventWindowRequestDict(TypedDict):
    dry_run: NotRequired[bool]
    force_delete: NotRequired[bool]
    instance_event_window_id: str
