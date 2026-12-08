from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .s3_object_tag import S3ObjectTag, S3ObjectTagDict


class ActionCreateStoreImageTaskRequest(SdkBaseModel):
    action: Literal["CreateStoreImageTask"] = Field(default="CreateStoreImageTask", alias="Action")
    version: Literal["2016-11-15"] = Field(default="2016-11-15", alias="Version")
    image_id: str = Field(alias="ImageId")
    """The ID of the AMI."""

    bucket: str = Field(alias="Bucket")
    """The name of the Amazon S3 bucket in which the AMI object will be stored. The bucket must be in the Region in
    which the request is being made. The AMI object appears in the bucket only after the upload task has completed."""

    s3_object_tags: Optional[list[S3ObjectTag]] = Field(default=UNSET, alias="S3ObjectTags")
    """The tags to apply to the AMI object that will be stored in the Amazon S3 bucket."""

    dry_run: Optional[bool] = Field(default=UNSET, alias="DryRun")
    """Checks whether you have the required permissions for the action, without actually making the request, and
    provides an error response. If you have the required permissions, the error response is DryRunOperation. Otherwise,
    it is UnauthorizedOperation."""


class ActionCreateStoreImageTaskRequestDict(TypedDict):
    action: Literal["CreateStoreImageTask"]
    version: Literal["2016-11-15"]
    image_id: str
    bucket: str
    s3_object_tags: NotRequired[list[S3ObjectTagDict]]
    dry_run: NotRequired[bool]
