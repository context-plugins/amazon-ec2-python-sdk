from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .filter import Filter, FilterDict


class ActionDescribeVpcBlockPublicAccessExclusionsRequest(SdkBaseModel):
    action: Literal["DescribeVpcBlockPublicAccessExclusions"] = Field(
        default="DescribeVpcBlockPublicAccessExclusions", alias="Action"
    )
    version: Literal["2016-11-15"] = Field(default="2016-11-15", alias="Version")
    dry_run: Optional[bool] = Field(default=UNSET, alias="DryRun")
    """Checks whether you have the required permissions for the action, without actually making the request, and
    provides an error response. If you have the required permissions, the error response is DryRunOperation. Otherwise,
    it is UnauthorizedOperation."""

    filters: Optional[list[Filter]] = Field(default=UNSET, alias="Filters")
    """Filters for the request: resource-arn - The Amazon Resource Name (ARN) of a exclusion.
    internet-gateway-exclusion-mode - The mode of a VPC BPA exclusion. Possible values: allow-bidirectional |
    allow-egress. state - The state of VPC BPA. Possible values: create-in-progress | create-complete |
    update-in-progress | update-complete | delete-in-progress | deleted-complete | disable-in-progress |
    disable-complete tag - The key/value combination of a tag assigned to the resource. Use the tag key in the filter
    name and the tag value as the filter value. For example, to find all resources that have a t"""

    exclusion_ids: Optional[list[str]] = Field(default=UNSET, alias="ExclusionIds")
    """IDs of exclusions."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """The token returned from a previous paginated request. Pagination continues from the end of the items returned by
    the previous request."""

    max_results: Optional[int] = Field(default=UNSET, alias="MaxResults")
    """The maximum number of items to return for this request. To get the next page of items, make another request with
    the token returned in the output. For more information, see Pagination."""


class ActionDescribeVpcBlockPublicAccessExclusionsRequestDict(TypedDict):
    action: Literal["DescribeVpcBlockPublicAccessExclusions"]
    version: Literal["2016-11-15"]
    dry_run: NotRequired[bool]
    filters: NotRequired[list[FilterDict]]
    exclusion_ids: NotRequired[list[str]]
    next_token: NotRequired[str]
    max_results: NotRequired[int]
