from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel


class RestoreSnapshotTierResult(SdkBaseModel):
    snapshot_id: Optional[str] = Field(default=UNSET, alias="SnapshotId")
    """The ID of the snapshot."""

    restore_start_time: Optional[RFC3339DateTime] = Field(default=UNSET, alias="RestoreStartTime")
    """The date and time when the snapshot restore process started."""

    restore_duration: Optional[int] = Field(default=UNSET, alias="RestoreDuration")
    """For temporary restores only. The number of days for which the archived snapshot is temporarily restored."""

    is_permanent_restore: Optional[bool] = Field(default=UNSET, alias="IsPermanentRestore")
    """Indicates whether the snapshot is permanently restored. true indicates a permanent restore. false indicates a
    temporary restore."""


class RestoreSnapshotTierResultDict(TypedDict):
    snapshot_id: NotRequired[str]
    restore_start_time: NotRequired[RFC3339DateTime]
    restore_duration: NotRequired[int]
    is_permanent_restore: NotRequired[bool]
