from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .instance_image_metadata import InstanceImageMetadata, InstanceImageMetadataDict


class DescribeInstanceImageMetadataResult(SdkBaseModel):
    instance_image_metadata: Optional[list[InstanceImageMetadata]] = Field(default=UNSET, alias="InstanceImageMetadata")
    """Information about the instance and the AMI used to launch the instance."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """The token to include in another request to get the next page of items. This value is null when there are no more
    items to return."""


class DescribeInstanceImageMetadataResultDict(TypedDict):
    instance_image_metadata: NotRequired[list[InstanceImageMetadataDict]]
    next_token: NotRequired[str]
