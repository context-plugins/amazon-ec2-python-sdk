from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class RestoreSnapshotFromRecycleBinRequest(SdkBaseModel):
    snapshot_id: str = Field(alias="SnapshotId")
    """The ID of the snapshot to restore."""

    dry_run: Optional[bool] = Field(default=UNSET, alias="DryRun")
    """Checks whether you have the required permissions for the action, without actually making the request, and
    provides an error response. If you have the required permissions, the error response is DryRunOperation. Otherwise,
    it is UnauthorizedOperation."""


class RestoreSnapshotFromRecycleBinRequestDict(TypedDict):
    snapshot_id: str
    dry_run: NotRequired[bool]
