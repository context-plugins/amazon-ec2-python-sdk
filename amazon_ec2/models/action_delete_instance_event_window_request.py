from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ActionDeleteInstanceEventWindowRequest(SdkBaseModel):
    action: Literal["DeleteInstanceEventWindow"] = Field(default="DeleteInstanceEventWindow", alias="Action")
    version: Literal["2016-11-15"] = Field(default="2016-11-15", alias="Version")
    dry_run: Optional[bool] = Field(default=UNSET, alias="DryRun")
    """Checks whether you have the required permissions for the action, without actually making the request, and
    provides an error response. If you have the required permissions, the error response is DryRunOperation. Otherwise,
    it is UnauthorizedOperation."""

    force_delete: Optional[bool] = Field(default=UNSET, alias="ForceDelete")
    """Specify true to force delete the event window. Use the force delete parameter if the event window is currently
    associated with targets."""

    instance_event_window_id: str = Field(alias="InstanceEventWindowId")
    """The ID of the event window."""


class ActionDeleteInstanceEventWindowRequestDict(TypedDict):
    action: Literal["DeleteInstanceEventWindow"]
    version: Literal["2016-11-15"]
    dry_run: NotRequired[bool]
    force_delete: NotRequired[bool]
    instance_event_window_id: str
