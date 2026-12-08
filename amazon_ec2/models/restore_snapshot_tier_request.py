from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class RestoreSnapshotTierRequest(SdkBaseModel):
    snapshot_id: str = Field(alias="SnapshotId")
    """The ID of the snapshot to restore."""

    temporary_restore_days: Optional[int] = Field(default=UNSET, alias="TemporaryRestoreDays")
    """Specifies the number of days for which to temporarily restore an archived snapshot. Required for temporary
    restores only. The snapshot will be automatically re-archived after this period. To temporarily restore an archived
    snapshot, specify the number of days and omit the PermanentRestore parameter or set it to false."""

    permanent_restore: Optional[bool] = Field(default=UNSET, alias="PermanentRestore")
    """Indicates whether to permanently restore an archived snapshot. To permanently restore an archived snapshot,
    specify true and omit the RestoreSnapshotTierRequest$TemporaryRestoreDays parameter."""

    dry_run: Optional[bool] = Field(default=UNSET, alias="DryRun")
    """Checks whether you have the required permissions for the action, without actually making the request, and
    provides an error response. If you have the required permissions, the error response is DryRunOperation. Otherwise,
    it is UnauthorizedOperation."""


class RestoreSnapshotTierRequestDict(TypedDict):
    snapshot_id: str
    temporary_restore_days: NotRequired[int]
    permanent_restore: NotRequired[bool]
    dry_run: NotRequired[bool]
