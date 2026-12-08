from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .user_bucket import UserBucket, UserBucketDict


class ImageDiskContainer(SdkBaseModel):
    description: Optional[str] = Field(default=UNSET, alias="Description")
    """The description of the disk image."""

    device_name: Optional[str] = Field(default=UNSET, alias="DeviceName")
    """The block device mapping for the disk."""

    format: Optional[str] = Field(default=UNSET, alias="Format")
    """The format of the disk image being imported. Valid values: OVA | VHD | VHDX | VMDK | RAW"""

    snapshot_id: Optional[str] = Field(default=UNSET, alias="SnapshotId")
    """The ID of the EBS snapshot to be used for importing the snapshot."""

    url: Optional[str] = Field(default=UNSET, alias="Url")
    """The URL to the Amazon S3-based disk image being imported. The URL can either be a https URL (https://..) or an
    Amazon S3 URL (s3://..)"""

    user_bucket: Optional[UserBucket] = Field(default=UNSET, alias="UserBucket")


class ImageDiskContainerDict(TypedDict):
    description: NotRequired[str]
    device_name: NotRequired[str]
    format: NotRequired[str]
    snapshot_id: NotRequired[str]
    url: NotRequired[str]
    user_bucket: NotRequired[UserBucketDict]
