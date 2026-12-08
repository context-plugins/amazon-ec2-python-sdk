from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .user_bucket import UserBucket, UserBucketDict


class SnapshotDiskContainer(SdkBaseModel):
    description: Optional[str] = Field(default=UNSET, alias="Description")
    """The description of the disk image being imported."""

    format: Optional[str] = Field(default=UNSET, alias="Format")
    """The format of the disk image being imported. Valid values: VHD | VMDK | RAW"""

    url: Optional[str] = Field(default=UNSET, alias="Url")
    """The URL to the Amazon S3-based disk image being imported. It can either be a https URL (https://..) or an Amazon
    S3 URL (s3://..)."""

    user_bucket: Optional[UserBucket] = Field(default=UNSET, alias="UserBucket")


class SnapshotDiskContainerDict(TypedDict):
    description: NotRequired[str]
    format: NotRequired[str]
    url: NotRequired[str]
    user_bucket: NotRequired[UserBucketDict]
