from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class UserBucketDetails(SdkBaseModel):
    s3_bucket: Optional[str] = Field(default=UNSET, alias="S3Bucket")
    """The Amazon S3 bucket from which the disk image was created."""

    s3_key: Optional[str] = Field(default=UNSET, alias="S3Key")
    """The file name of the disk image."""


class UserBucketDetailsDict(TypedDict):
    s3_bucket: NotRequired[str]
    s3_key: NotRequired[str]
