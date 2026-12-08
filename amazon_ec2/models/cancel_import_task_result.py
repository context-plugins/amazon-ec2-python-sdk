from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class CancelImportTaskResult(SdkBaseModel):
    import_task_id: Optional[str] = Field(default=UNSET, alias="ImportTaskId")
    """The ID of the task being canceled."""

    previous_state: Optional[str] = Field(default=UNSET, alias="PreviousState")
    """The current state of the task being canceled."""

    state: Optional[str] = Field(default=UNSET, alias="State")
    """The current state of the task being canceled."""


class CancelImportTaskResultDict(TypedDict):
    import_task_id: NotRequired[str]
    previous_state: NotRequired[str]
    state: NotRequired[str]
