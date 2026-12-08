from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class GetConsoleScreenshotRequest(SdkBaseModel):
    dry_run: Optional[bool] = Field(default=UNSET, alias="DryRun")
    """Checks whether you have the required permissions for the operation, without actually making the request, and
    provides an error response. If you have the required permissions, the error response is DryRunOperation. Otherwise,
    it is UnauthorizedOperation."""

    instance_id: str = Field(alias="InstanceId")
    """The ID of the instance."""

    wake_up: Optional[bool] = Field(default=UNSET, alias="WakeUp")
    """When set to true, acts as keystroke input and wakes up an instance that's in standby or "sleep" mode."""


class GetConsoleScreenshotRequestDict(TypedDict):
    dry_run: NotRequired[bool]
    instance_id: str
    wake_up: NotRequired[bool]
