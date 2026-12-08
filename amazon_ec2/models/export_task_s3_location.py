from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ExportTaskS3Location(SdkBaseModel):
    s3_bucket: Optional[str] = Field(default=UNSET, alias="S3Bucket")
    """The destination Amazon S3 bucket."""

    s3_prefix: Optional[str] = Field(default=UNSET, alias="S3Prefix")
    """The prefix (logical hierarchy) in the bucket."""


class ExportTaskS3LocationDict(TypedDict):
    s3_bucket: NotRequired[str]
    s3_prefix: NotRequired[str]
