from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.resource_type_amazon_elastic_compute_cloud_launch_template_version_api import (
    ResourceTypeAmazonElasticComputeCloudLaunchTemplateVersionApiOrStr,
)
from .tag_model import TagModel, TagModelDict


class LaunchTemplateTagSpecificationRequest(SdkBaseModel):
    resource_type: Optional[ResourceTypeAmazonElasticComputeCloudLaunchTemplateVersionApiOrStr] = Field(
        default=UNSET, alias="ResourceType"
    )
    """The type of resource to tag. Valid Values lists all resource types for Amazon EC2 that can be tagged. When you
    create a launch template, you can specify tags for the following resource types only: instance | volume |
    network-interface | spot-instances-request. If the instance does not include the resource type that you specify, the
    instance launch fails. For example, not all instance types include a volume. To tag a resource after it has been
    created, see CreateTags."""

    tags: Optional[list[TagModel]] = Field(default=UNSET, alias="Tags")
    """The tags to apply to the resource."""


class LaunchTemplateTagSpecificationRequestDict(TypedDict):
    resource_type: NotRequired[ResourceTypeAmazonElasticComputeCloudLaunchTemplateVersionApiOrStr]
    tags: NotRequired[list[TagModelDict]]
