from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .enums.last_tiering_operation_status import LastTieringOperationStatusOrStr
from .enums.status_snapshot_tier_status import StatusSnapshotTierStatusOrStr
from .enums.storage_tier import StorageTierOrStr
from .tag_model import TagModel, TagModelDict


class SnapshotTierStatus(SdkBaseModel):
    snapshot_id: Optional[str] = Field(default=UNSET, alias="SnapshotId")
    """The ID of the snapshot."""

    volume_id: Optional[str] = Field(default=UNSET, alias="VolumeId")
    """The ID of the volume from which the snapshot was created."""

    status: Optional[StatusSnapshotTierStatusOrStr] = Field(default=UNSET, alias="Status")
    """The state of the snapshot."""

    owner_id: Optional[str] = Field(default=UNSET, alias="OwnerId")
    """The ID of the Amazon Web Services account that owns the snapshot."""

    tags: Optional[list[TagModel]] = Field(default=UNSET, alias="Tags")
    """The tags that are assigned to the snapshot."""

    storage_tier: Optional[StorageTierOrStr] = Field(default=UNSET, alias="StorageTier")
    """The storage tier in which the snapshot is stored. standard indicates that the snapshot is stored in the standard
    snapshot storage tier and that it is ready for use. archive indicates that the snapshot is currently archived and
    that it must be restored before it can be used."""

    last_tiering_start_time: Optional[RFC3339DateTime] = Field(default=UNSET, alias="LastTieringStartTime")
    """The date and time when the last archive or restore process was started."""

    last_tiering_progress: Optional[int] = Field(default=UNSET, alias="LastTieringProgress")
    """The progress of the last archive or restore process, as a percentage."""

    last_tiering_operation_status: Optional[LastTieringOperationStatusOrStr] = Field(
        default=UNSET, alias="LastTieringOperationStatus"
    )
    """The status of the last archive or restore process."""

    last_tiering_operation_status_detail: Optional[str] = Field(default=UNSET, alias="LastTieringOperationStatusDetail")
    """A message describing the status of the last archive or restore process."""

    archival_complete_time: Optional[RFC3339DateTime] = Field(default=UNSET, alias="ArchivalCompleteTime")
    """The date and time when the last archive process was completed."""

    restore_expiry_time: Optional[RFC3339DateTime] = Field(default=UNSET, alias="RestoreExpiryTime")
    """Only for archived snapshots that are temporarily restored. Indicates the date and time when a temporarily
    restored snapshot will be automatically re-archived."""


class SnapshotTierStatusDict(TypedDict):
    snapshot_id: NotRequired[str]
    volume_id: NotRequired[str]
    status: NotRequired[StatusSnapshotTierStatusOrStr]
    owner_id: NotRequired[str]
    tags: NotRequired[list[TagModelDict]]
    storage_tier: NotRequired[StorageTierOrStr]
    last_tiering_start_time: NotRequired[RFC3339DateTime]
    last_tiering_progress: NotRequired[int]
    last_tiering_operation_status: NotRequired[LastTieringOperationStatusOrStr]
    last_tiering_operation_status_detail: NotRequired[str]
    archival_complete_time: NotRequired[RFC3339DateTime]
    restore_expiry_time: NotRequired[RFC3339DateTime]
