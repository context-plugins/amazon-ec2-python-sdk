from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .user_bucket_details import UserBucketDetails, UserBucketDetailsDict


class SnapshotDetail(SdkBaseModel):
    description: Optional[str] = Field(default=UNSET, alias="Description")
    """A description for the snapshot."""

    device_name: Optional[str] = Field(default=UNSET, alias="DeviceName")
    """The block device mapping for the snapshot."""

    disk_image_size: Optional[float] = Field(default=UNSET, alias="DiskImageSize")
    """The size of the disk in the snapshot, in GiB."""

    format: Optional[str] = Field(default=UNSET, alias="Format")
    """The format of the disk image from which the snapshot is created."""

    progress: Optional[str] = Field(default=UNSET, alias="Progress")
    """The percentage of progress for the task."""

    snapshot_id: Optional[str] = Field(default=UNSET, alias="SnapshotId")
    """The snapshot ID of the disk being imported."""

    status: Optional[str] = Field(default=UNSET, alias="Status")
    """A brief status of the snapshot creation."""

    status_message: Optional[str] = Field(default=UNSET, alias="StatusMessage")
    """A detailed status message for the snapshot creation."""

    url: Optional[str] = Field(default=UNSET, alias="Url")
    """The URL used to access the disk image."""

    user_bucket: Optional[UserBucketDetails] = Field(default=UNSET, alias="UserBucket")


class SnapshotDetailDict(TypedDict):
    description: NotRequired[str]
    device_name: NotRequired[str]
    disk_image_size: NotRequired[float]
    format: NotRequired[str]
    progress: NotRequired[str]
    snapshot_id: NotRequired[str]
    status: NotRequired[str]
    status_message: NotRequired[str]
    url: NotRequired[str]
    user_bucket: NotRequired[UserBucketDetailsDict]
