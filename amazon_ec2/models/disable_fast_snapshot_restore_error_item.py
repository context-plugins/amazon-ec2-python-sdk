from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .disable_fast_snapshot_restore_state_error_item import (
    DisableFastSnapshotRestoreStateErrorItem,
    DisableFastSnapshotRestoreStateErrorItemDict,
)


class DisableFastSnapshotRestoreErrorItem(SdkBaseModel):
    snapshot_id: Optional[str] = Field(default=UNSET, alias="SnapshotId")
    """The ID of the snapshot."""

    fast_snapshot_restore_state_errors: Optional[list[DisableFastSnapshotRestoreStateErrorItem]] = Field(
        default=UNSET, alias="FastSnapshotRestoreStateErrors"
    )
    """The errors."""


class DisableFastSnapshotRestoreErrorItemDict(TypedDict):
    snapshot_id: NotRequired[str]
    fast_snapshot_restore_state_errors: NotRequired[list[DisableFastSnapshotRestoreStateErrorItemDict]]
