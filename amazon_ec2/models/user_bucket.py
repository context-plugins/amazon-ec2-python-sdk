from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class UserBucket(SdkBaseModel):
    s3_bucket: Optional[str] = Field(default=UNSET, alias="S3Bucket")
    """The name of the Amazon S3 bucket where the disk image is located."""

    s3_key: Optional[str] = Field(default=UNSET, alias="S3Key")
    """The file name of the disk image."""


class UserBucketDict(TypedDict):
    s3_bucket: NotRequired[str]
    s3_key: NotRequired[str]
