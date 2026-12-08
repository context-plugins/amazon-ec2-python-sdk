from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .enums.sse_type import SseTypeOrStr
from .enums.state_restore_snapshot_from_recycle_bin_result import StateRestoreSnapshotFromRecycleBinResultOrStr


class RestoreSnapshotFromRecycleBinResult(SdkBaseModel):
    snapshot_id: Optional[str] = Field(default=UNSET, alias="SnapshotId")
    """The ID of the snapshot."""

    outpost_arn: Optional[str] = Field(default=UNSET, alias="OutpostArn")
    """The ARN of the Outpost on which the snapshot is stored. For more information, see Amazon EBS local snapshots on
    Outposts in the Amazon EBS User Guide."""

    description: Optional[str] = Field(default=UNSET, alias="Description")
    """The description for the snapshot."""

    encrypted: Optional[bool] = Field(default=UNSET, alias="Encrypted")
    """Indicates whether the snapshot is encrypted."""

    owner_id: Optional[str] = Field(default=UNSET, alias="OwnerId")
    """The ID of the Amazon Web Services account that owns the EBS snapshot."""

    progress: Optional[str] = Field(default=UNSET, alias="Progress")
    """The progress of the snapshot, as a percentage."""

    start_time: Optional[RFC3339DateTime] = Field(default=UNSET, alias="StartTime")
    """The time stamp when the snapshot was initiated."""

    state: Optional[StateRestoreSnapshotFromRecycleBinResultOrStr] = Field(default=UNSET, alias="State")
    """The state of the snapshot."""

    volume_id: Optional[str] = Field(default=UNSET, alias="VolumeId")
    """The ID of the volume that was used to create the snapshot."""

    volume_size: Optional[int] = Field(default=UNSET, alias="VolumeSize")
    """The size of the volume, in GiB."""

    sse_type: Optional[SseTypeOrStr] = Field(default=UNSET, alias="SseType")
    """Reserved for future use."""


class RestoreSnapshotFromRecycleBinResultDict(TypedDict):
    snapshot_id: NotRequired[str]
    outpost_arn: NotRequired[str]
    description: NotRequired[str]
    encrypted: NotRequired[bool]
    owner_id: NotRequired[str]
    progress: NotRequired[str]
    start_time: NotRequired[RFC3339DateTime]
    state: NotRequired[StateRestoreSnapshotFromRecycleBinResultOrStr]
    volume_id: NotRequired[str]
    volume_size: NotRequired[int]
    sse_type: NotRequired[SseTypeOrStr]
