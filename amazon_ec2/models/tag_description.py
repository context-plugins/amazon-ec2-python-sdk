from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.resource_type_amazon_elastic_compute_cloud_tag_api import ResourceTypeAmazonElasticComputeCloudTagApiOrStr


class TagDescription(SdkBaseModel):
    key: Optional[str] = Field(default=UNSET, alias="Key")
    """The tag key."""

    resource_id: Optional[str] = Field(default=UNSET, alias="ResourceId")
    """The ID of the resource."""

    resource_type: Optional[ResourceTypeAmazonElasticComputeCloudTagApiOrStr] = Field(
        default=UNSET, alias="ResourceType"
    )
    """The resource type."""

    value: Optional[str] = Field(default=UNSET, alias="Value")
    """The tag value."""


class TagDescriptionDict(TypedDict):
    key: NotRequired[str]
    resource_id: NotRequired[str]
    resource_type: NotRequired[ResourceTypeAmazonElasticComputeCloudTagApiOrStr]
    value: NotRequired[str]
