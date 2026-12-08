from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .snapshot_info import SnapshotInfo, SnapshotInfoDict


class CreateSnapshotsResult(SdkBaseModel):
    snapshots: Optional[list[SnapshotInfo]] = Field(default=UNSET, alias="Snapshots")
    """List of snapshots."""


class CreateSnapshotsResultDict(TypedDict):
    snapshots: NotRequired[list[SnapshotInfoDict]]
