from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .disable_fast_snapshot_restore_error_item import (
    DisableFastSnapshotRestoreErrorItem,
    DisableFastSnapshotRestoreErrorItemDict,
)
from .disable_fast_snapshot_restore_success_item import (
    DisableFastSnapshotRestoreSuccessItem,
    DisableFastSnapshotRestoreSuccessItemDict,
)


class DisableFastSnapshotRestoresResult(SdkBaseModel):
    successful: Optional[list[DisableFastSnapshotRestoreSuccessItem]] = Field(default=UNSET, alias="Successful")
    """Information about the snapshots for which fast snapshot restores were successfully disabled."""

    unsuccessful: Optional[list[DisableFastSnapshotRestoreErrorItem]] = Field(default=UNSET, alias="Unsuccessful")
    """Information about the snapshots for which fast snapshot restores could not be disabled."""


class DisableFastSnapshotRestoresResultDict(TypedDict):
    successful: NotRequired[list[DisableFastSnapshotRestoreSuccessItemDict]]
    unsuccessful: NotRequired[list[DisableFastSnapshotRestoreErrorItemDict]]
