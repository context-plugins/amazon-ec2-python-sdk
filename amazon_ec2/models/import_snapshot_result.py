from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .snapshot_task_detail import SnapshotTaskDetail, SnapshotTaskDetailDict
from .tag_model import TagModel, TagModelDict


class ImportSnapshotResult(SdkBaseModel):
    description: Optional[str] = Field(default=UNSET, alias="Description")
    """A description of the import snapshot task."""

    import_task_id: Optional[str] = Field(default=UNSET, alias="ImportTaskId")
    """The ID of the import snapshot task."""

    snapshot_task_detail: Optional[SnapshotTaskDetail] = Field(default=UNSET, alias="SnapshotTaskDetail")
    tags: Optional[list[TagModel]] = Field(default=UNSET, alias="Tags")
    """Any tags assigned to the import snapshot task."""


class ImportSnapshotResultDict(TypedDict):
    description: NotRequired[str]
    import_task_id: NotRequired[str]
    snapshot_task_detail: NotRequired[SnapshotTaskDetailDict]
    tags: NotRequired[list[TagModelDict]]
