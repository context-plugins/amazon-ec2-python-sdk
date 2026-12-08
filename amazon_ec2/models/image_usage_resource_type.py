from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .image_usage_resource_type_option import ImageUsageResourceTypeOption, ImageUsageResourceTypeOptionDict


class ImageUsageResourceType(SdkBaseModel):
    resource_type: Optional[str] = Field(default=UNSET, alias="ResourceType")
    """The resource type. Valid values: ec2:Instance | ec2:LaunchTemplate"""

    resource_type_options: Optional[list[ImageUsageResourceTypeOption]] = Field(
        default=UNSET, alias="ResourceTypeOptions"
    )
    """The options that affect the scope of the report. Valid only when ResourceType is ec2:LaunchTemplate."""


class ImageUsageResourceTypeDict(TypedDict):
    resource_type: NotRequired[str]
    resource_type_options: NotRequired[list[ImageUsageResourceTypeOptionDict]]
