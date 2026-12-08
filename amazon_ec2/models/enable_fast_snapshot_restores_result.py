from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enable_fast_snapshot_restore_error_item import (
    EnableFastSnapshotRestoreErrorItem,
    EnableFastSnapshotRestoreErrorItemDict,
)
from .enable_fast_snapshot_restore_success_item import (
    EnableFastSnapshotRestoreSuccessItem,
    EnableFastSnapshotRestoreSuccessItemDict,
)


class EnableFastSnapshotRestoresResult(SdkBaseModel):
    successful: Optional[list[EnableFastSnapshotRestoreSuccessItem]] = Field(default=UNSET, alias="Successful")
    """Information about the snapshots for which fast snapshot restores were successfully enabled."""

    unsuccessful: Optional[list[EnableFastSnapshotRestoreErrorItem]] = Field(default=UNSET, alias="Unsuccessful")
    """Information about the snapshots for which fast snapshot restores could not be enabled."""


class EnableFastSnapshotRestoresResultDict(TypedDict):
    successful: NotRequired[list[EnableFastSnapshotRestoreSuccessItemDict]]
    unsuccessful: NotRequired[list[EnableFastSnapshotRestoreErrorItemDict]]
