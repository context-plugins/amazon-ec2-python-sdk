from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.resource_type_launch_template_tag_specification import ResourceTypeLaunchTemplateTagSpecificationOrStr
from .tag_model import TagModel, TagModelDict


class LaunchTemplateTagSpecification(SdkBaseModel):
    resource_type: Optional[ResourceTypeLaunchTemplateTagSpecificationOrStr] = Field(
        default=UNSET, alias="ResourceType"
    )
    """The type of resource to tag."""

    tags: Optional[list[TagModel]] = Field(default=UNSET, alias="Tags")
    """The tags for the resource."""


class LaunchTemplateTagSpecificationDict(TypedDict):
    resource_type: NotRequired[ResourceTypeLaunchTemplateTagSpecificationOrStr]
    tags: NotRequired[list[TagModelDict]]
