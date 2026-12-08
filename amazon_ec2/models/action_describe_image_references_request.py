from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .resource_type_request import ResourceTypeRequest, ResourceTypeRequestDict


class ActionDescribeImageReferencesRequest(SdkBaseModel):
    action: Literal["DescribeImageReferences"] = Field(default="DescribeImageReferences", alias="Action")
    version: Literal["2016-11-15"] = Field(default="2016-11-15", alias="Version")
    image_ids: list[str] = Field(alias="ImageIds")
    """The IDs of the images to check for resource references."""

    include_all_resource_types: Optional[bool] = Field(default=UNSET, alias="IncludeAllResourceTypes")
    """Specifies whether to check all supported Amazon Web Services resource types for image references. When specified,
    default values are applied for ResourceTypeOptions. For the default values, see How AMI reference checks work in the
    Amazon EC2 User Guide. If you also specify ResourceTypes with ResourceTypeOptions, your specified values override
    the default values. Supported resource types: ec2:Instance | ec2:LaunchTemplate | ssm:Parameter |
    imagebuilder:ImageRecipe | imagebuilder:ContainerRecipe Either IncludeAllResourceTypes or ResourceTypes must be
    specified."""

    resource_types: Optional[list[ResourceTypeRequest]] = Field(default=UNSET, alias="ResourceTypes")
    """The Amazon Web Services resource types to check for image references. Either IncludeAllResourceTypes or
    ResourceTypes must be specified."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """The token returned from a previous paginated request. Pagination continues from the end of the items returned by
    the previous request."""

    dry_run: Optional[bool] = Field(default=UNSET, alias="DryRun")
    """Checks whether you have the required permissions for the action, without actually making the request, and
    provides an error response. If you have the required permissions, the error response is DryRunOperation. Otherwise,
    it is UnauthorizedOperation."""

    max_results: Optional[int] = Field(default=UNSET, alias="MaxResults")
    """The maximum number of items to return for this request. To get the next page of items, make another request with
    the token returned in the output. For more information, see Pagination."""


class ActionDescribeImageReferencesRequestDict(TypedDict):
    action: Literal["DescribeImageReferences"]
    version: Literal["2016-11-15"]
    image_ids: list[str]
    include_all_resource_types: NotRequired[bool]
    resource_types: NotRequired[list[ResourceTypeRequestDict]]
    next_token: NotRequired[str]
    dry_run: NotRequired[bool]
    max_results: NotRequired[int]
