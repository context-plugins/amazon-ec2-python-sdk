from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ActionCancelImportTaskRequest(SdkBaseModel):
    action: Literal["CancelImportTask"] = Field(default="CancelImportTask", alias="Action")
    version: Literal["2016-11-15"] = Field(default="2016-11-15", alias="Version")
    cancel_reason: Optional[str] = Field(default=UNSET, alias="CancelReason")
    """The reason for canceling the task."""

    dry_run: Optional[bool] = Field(default=UNSET, alias="DryRun")
    """Checks whether you have the required permissions for the action, without actually making the request, and
    provides an error response. If you have the required permissions, the error response is DryRunOperation. Otherwise,
    it is UnauthorizedOperation."""

    import_task_id: Optional[str] = Field(default=UNSET, alias="ImportTaskId")
    """The ID of the import image or import snapshot task to be canceled."""


class ActionCancelImportTaskRequestDict(TypedDict):
    action: Literal["CancelImportTask"]
    version: Literal["2016-11-15"]
    cancel_reason: NotRequired[str]
    dry_run: NotRequired[bool]
    import_task_id: NotRequired[str]
