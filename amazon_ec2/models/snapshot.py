from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .enums.sse_type import SseTypeOrStr
from .enums.state_snapshot import StateSnapshotOrStr
from .enums.storage_tier import StorageTierOrStr
from .enums.transfer_type import TransferTypeOrStr
from .tag_model import TagModel, TagModelDict


class Snapshot(SdkBaseModel):
    owner_alias: Optional[str] = Field(default=UNSET, alias="OwnerAlias")
    """The Amazon Web Services owner alias, from an Amazon-maintained list (amazon). This is not the user-configured
    Amazon Web Services account alias set using the IAM console."""

    outpost_arn: Optional[str] = Field(default=UNSET, alias="OutpostArn")
    """The ARN of the Outpost on which the snapshot is stored. For more information, see Amazon EBS local snapshots on
    Outposts in the Amazon EBS User Guide."""

    tags: Optional[list[TagModel]] = Field(default=UNSET, alias="Tags")
    """Any tags assigned to the snapshot."""

    storage_tier: Optional[StorageTierOrStr] = Field(default=UNSET, alias="StorageTier")
    """The storage tier in which the snapshot is stored. standard indicates that the snapshot is stored in the standard
    snapshot storage tier and that it is ready for use. archive indicates that the snapshot is currently archived and
    that it must be restored before it can be used."""

    restore_expiry_time: Optional[RFC3339DateTime] = Field(default=UNSET, alias="RestoreExpiryTime")
    """Only for archived snapshots that are temporarily restored. Indicates the date and time when a temporarily
    restored snapshot will be automatically re-archived."""

    sse_type: Optional[SseTypeOrStr] = Field(default=UNSET, alias="SseType")
    """Reserved for future use."""

    availability_zone: Optional[str] = Field(default=UNSET, alias="AvailabilityZone")
    """The Availability Zone or Local Zone of the snapshot. For example, us-west-1a (Availability Zone) or
    us-west-2-lax-1a (Local Zone)."""

    transfer_type: Optional[TransferTypeOrStr] = Field(default=UNSET, alias="TransferType")
    """Only for snapshot copies. Indicates whether the snapshot copy was created with a standard or time-based snapshot
    copy operation. Time-based snapshot copy operations complete within the completion duration specified in the
    request. Standard snapshot copy operations are completed on a best-effort basis. standard - The snapshot copy was
    created with a standard snapshot copy operation. time-based - The snapshot copy was created with a time-based
    snapshot copy operation."""

    completion_duration_minutes: Optional[int] = Field(default=UNSET, alias="CompletionDurationMinutes")
    """Only for snapshot copies created with time-based snapshot copy operations. The completion duration requested for
    the time-based snapshot copy operation."""

    completion_time: Optional[RFC3339DateTime] = Field(default=UNSET, alias="CompletionTime")
    """The time stamp when the snapshot was completed."""

    full_snapshot_size_in_bytes: Optional[int] = Field(default=UNSET, alias="FullSnapshotSizeInBytes")
    """The full size of the snapshot, in bytes. This is not the incremental size of the snapshot. This is the full
    snapshot size and represents the size of all the blocks that were written to the source volume at the time the
    snapshot was created."""

    snapshot_id: Optional[str] = Field(default=UNSET, alias="SnapshotId")
    """The ID of the snapshot. Each snapshot receives a unique identifier when it is created."""

    volume_id: Optional[str] = Field(default=UNSET, alias="VolumeId")
    """The ID of the volume that was used to create the snapshot. Snapshots created by a copy snapshot operation have an
    arbitrary volume ID that you should not use for any purpose."""

    state: Optional[StateSnapshotOrStr] = Field(default=UNSET, alias="State")
    """The snapshot state."""

    state_message: Optional[str] = Field(default=UNSET, alias="StateMessage")
    """Encrypted Amazon EBS snapshots are copied asynchronously. If a snapshot copy operation fails (for example, if the
    proper KMS permissions are not obtained) this field displays error state details to help you diagnose why the error
    occurred. This parameter is only returned by DescribeSnapshots."""

    start_time: Optional[RFC3339DateTime] = Field(default=UNSET, alias="StartTime")
    """The time stamp when the snapshot was initiated."""

    progress: Optional[str] = Field(default=UNSET, alias="Progress")
    """The progress of the snapshot, as a percentage."""

    owner_id: Optional[str] = Field(default=UNSET, alias="OwnerId")
    """The ID of the Amazon Web Services account that owns the EBS snapshot."""

    description: Optional[str] = Field(default=UNSET, alias="Description")
    """The description for the snapshot."""

    volume_size: Optional[int] = Field(default=UNSET, alias="VolumeSize")
    """The size of the volume, in GiB."""

    encrypted: Optional[bool] = Field(default=UNSET, alias="Encrypted")
    """Indicates whether the snapshot is encrypted."""

    kms_key_id: Optional[str] = Field(default=UNSET, alias="KmsKeyId")
    """The Amazon Resource Name (ARN) of the KMS key that was used to protect the volume encryption key for the parent
    volume."""

    data_encryption_key_id: Optional[str] = Field(default=UNSET, alias="DataEncryptionKeyId")
    """The data encryption key identifier for the snapshot. This value is a unique identifier that corresponds to the
    data encryption key that was used to encrypt the original volume or snapshot copy. Because data encryption keys are
    inherited by volumes created from snapshots, and vice versa, if snapshots share the same data encryption key
    identifier, then they belong to the same volume/snapshot lineage. This parameter is only returned by
    DescribeSnapshots."""


class SnapshotDict(TypedDict):
    owner_alias: NotRequired[str]
    outpost_arn: NotRequired[str]
    tags: NotRequired[list[TagModelDict]]
    storage_tier: NotRequired[StorageTierOrStr]
    restore_expiry_time: NotRequired[RFC3339DateTime]
    sse_type: NotRequired[SseTypeOrStr]
    availability_zone: NotRequired[str]
    transfer_type: NotRequired[TransferTypeOrStr]
    completion_duration_minutes: NotRequired[int]
    completion_time: NotRequired[RFC3339DateTime]
    full_snapshot_size_in_bytes: NotRequired[int]
    snapshot_id: NotRequired[str]
    volume_id: NotRequired[str]
    state: NotRequired[StateSnapshotOrStr]
    state_message: NotRequired[str]
    start_time: NotRequired[RFC3339DateTime]
    progress: NotRequired[str]
    owner_id: NotRequired[str]
    description: NotRequired[str]
    volume_size: NotRequired[int]
    encrypted: NotRequired[bool]
    kms_key_id: NotRequired[str]
    data_encryption_key_id: NotRequired[str]
