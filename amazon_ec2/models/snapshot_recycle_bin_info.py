from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel


class SnapshotRecycleBinInfo(SdkBaseModel):
    snapshot_id: Optional[str] = Field(default=UNSET, alias="SnapshotId")
    """The ID of the snapshot."""

    recycle_bin_enter_time: Optional[RFC3339DateTime] = Field(default=UNSET, alias="RecycleBinEnterTime")
    """The date and time when the snapshot entered the Recycle Bin."""

    recycle_bin_exit_time: Optional[RFC3339DateTime] = Field(default=UNSET, alias="RecycleBinExitTime")
    """The date and time when the snapshot is to be permanently deleted from the Recycle Bin."""

    description: Optional[str] = Field(default=UNSET, alias="Description")
    """The description for the snapshot."""

    volume_id: Optional[str] = Field(default=UNSET, alias="VolumeId")
    """The ID of the volume from which the snapshot was created."""


class SnapshotRecycleBinInfoDict(TypedDict):
    snapshot_id: NotRequired[str]
    recycle_bin_enter_time: NotRequired[RFC3339DateTime]
    recycle_bin_exit_time: NotRequired[RFC3339DateTime]
    description: NotRequired[str]
    volume_id: NotRequired[str]
