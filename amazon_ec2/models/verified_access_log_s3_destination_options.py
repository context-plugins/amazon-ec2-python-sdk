from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class VerifiedAccessLogS3DestinationOptions(SdkBaseModel):
    enabled: bool = Field(alias="Enabled")
    """Indicates whether logging is enabled."""

    bucket_name: Optional[str] = Field(default=UNSET, alias="BucketName")
    """The bucket name."""

    prefix: Optional[str] = Field(default=UNSET, alias="Prefix")
    """The bucket prefix."""

    bucket_owner: Optional[str] = Field(default=UNSET, alias="BucketOwner")
    """The ID of the Amazon Web Services account that owns the Amazon S3 bucket."""


class VerifiedAccessLogS3DestinationOptionsDict(TypedDict):
    enabled: bool
    bucket_name: NotRequired[str]
    prefix: NotRequired[str]
    bucket_owner: NotRequired[str]
