from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .user_bucket_details import UserBucketDetails, UserBucketDetailsDict


class SnapshotTaskDetail(SdkBaseModel):
    description: Optional[str] = Field(default=UNSET, alias="Description")
    """The description of the disk image being imported."""

    disk_image_size: Optional[float] = Field(default=UNSET, alias="DiskImageSize")
    """The size of the disk in the snapshot, in GiB."""

    encrypted: Optional[bool] = Field(default=UNSET, alias="Encrypted")
    """Indicates whether the snapshot is encrypted."""

    format: Optional[str] = Field(default=UNSET, alias="Format")
    """The format of the disk image from which the snapshot is created."""

    kms_key_id: Optional[str] = Field(default=UNSET, alias="KmsKeyId")
    """The identifier for the KMS key that was used to create the encrypted snapshot."""

    progress: Optional[str] = Field(default=UNSET, alias="Progress")
    """The percentage of completion for the import snapshot task."""

    snapshot_id: Optional[str] = Field(default=UNSET, alias="SnapshotId")
    """The snapshot ID of the disk being imported."""

    status: Optional[str] = Field(default=UNSET, alias="Status")
    """A brief status for the import snapshot task."""

    status_message: Optional[str] = Field(default=UNSET, alias="StatusMessage")
    """A detailed status message for the import snapshot task."""

    url: Optional[str] = Field(default=UNSET, alias="Url")
    """The URL of the disk image from which the snapshot is created."""

    user_bucket: Optional[UserBucketDetails] = Field(default=UNSET, alias="UserBucket")


class SnapshotTaskDetailDict(TypedDict):
    description: NotRequired[str]
    disk_image_size: NotRequired[float]
    encrypted: NotRequired[bool]
    format: NotRequired[str]
    kms_key_id: NotRequired[str]
    progress: NotRequired[str]
    snapshot_id: NotRequired[str]
    status: NotRequired[str]
    status_message: NotRequired[str]
    url: NotRequired[str]
    user_bucket: NotRequired[UserBucketDetailsDict]
