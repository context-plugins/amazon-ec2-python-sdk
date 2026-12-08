from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .import_snapshot_task import ImportSnapshotTask, ImportSnapshotTaskDict


class DescribeImportSnapshotTasksResult(SdkBaseModel):
    import_snapshot_tasks: Optional[list[ImportSnapshotTask]] = Field(default=UNSET, alias="ImportSnapshotTasks")
    """A list of zero or more import snapshot tasks that are currently active or were completed or canceled in the
    previous 7 days."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """The token to use to get the next page of results. This value is null when there are no more results to return."""


class DescribeImportSnapshotTasksResultDict(TypedDict):
    import_snapshot_tasks: NotRequired[list[ImportSnapshotTaskDict]]
    next_token: NotRequired[str]
