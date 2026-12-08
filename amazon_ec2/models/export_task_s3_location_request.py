from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ExportTaskS3LocationRequest(SdkBaseModel):
    s3_bucket: str = Field(alias="S3Bucket")
    """The destination Amazon S3 bucket."""

    s3_prefix: Optional[str] = Field(default=UNSET, alias="S3Prefix")
    """The prefix (logical hierarchy) in the bucket."""


class ExportTaskS3LocationRequestDict(TypedDict):
    s3_bucket: str
    s3_prefix: NotRequired[str]
