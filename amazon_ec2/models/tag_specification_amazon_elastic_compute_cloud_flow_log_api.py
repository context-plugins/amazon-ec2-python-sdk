from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.resource_type_tag_specification import ResourceTypeTagSpecificationOrStr
from .tag_model import TagModel, TagModelDict


class TagSpecificationAmazonElasticComputeCloudFlowLogApi(SdkBaseModel):
    resource_type: Optional[ResourceTypeTagSpecificationOrStr] = Field(default=UNSET, alias="ResourceType")
    """The type of resource to tag on creation."""

    tags: Optional[list[TagModel]] = Field(default=UNSET, alias="Tags")
    """The tags to apply to the resource."""


class TagSpecificationAmazonElasticComputeCloudFlowLogApiDict(TypedDict):
    resource_type: NotRequired[ResourceTypeTagSpecificationOrStr]
    tags: NotRequired[list[TagModelDict]]
