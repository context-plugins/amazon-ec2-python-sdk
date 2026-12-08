from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .filter import Filter, FilterDict


class ActionDescribeClassicLinkInstancesRequest(SdkBaseModel):
    action: Literal["DescribeClassicLinkInstances"] = Field(default="DescribeClassicLinkInstances", alias="Action")
    version: Literal["2016-11-15"] = Field(default="2016-11-15", alias="Version")
    dry_run: Optional[bool] = Field(default=UNSET, alias="DryRun")
    """Checks whether you have the required permissions for the action, without actually making the request, and
    provides an error response. If you have the required permissions, the error response is DryRunOperation. Otherwise,
    it is UnauthorizedOperation."""

    instance_ids: Optional[list[str]] = Field(default=UNSET, alias="InstanceIds")
    """The instance IDs. Must be instances linked to a VPC through ClassicLink."""

    filters: Optional[list[Filter]] = Field(default=UNSET, alias="Filters")
    """The filters. group-id - The ID of a VPC security group that's associated with the instance. instance-id - The ID
    of the instance. tag - The key/value combination of a tag assigned to the resource. Use the tag key in the filter
    name and the tag value as the filter value. For example, to find all resources that have a tag with the key Owner
    and the value TeamA, specify tag:Owner for the filter name and TeamA for the filter value. tag-key - The key of a
    tag assigned to the resource. Use this filter to find all resources assigned a tag with a specific key, regardless
    of the tag value. vpc-id - The"""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """The token returned from a previous paginated request. Pagination continues from the end of the items returned by
    the previous request."""

    max_results: Optional[int] = Field(default=UNSET, alias="MaxResults")
    """The maximum number of items to return for this request. To get the next page of items, make another request with
    the token returned in the output. For more information, see Pagination. Constraint: If the value is greater than
    1000, we return only 1000 items."""


class ActionDescribeClassicLinkInstancesRequestDict(TypedDict):
    action: Literal["DescribeClassicLinkInstances"]
    version: Literal["2016-11-15"]
    dry_run: NotRequired[bool]
    instance_ids: NotRequired[list[str]]
    filters: NotRequired[list[FilterDict]]
    next_token: NotRequired[str]
    max_results: NotRequired[int]
