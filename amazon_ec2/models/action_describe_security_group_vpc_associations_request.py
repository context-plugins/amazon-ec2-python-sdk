from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .filter import Filter, FilterDict


class ActionDescribeSecurityGroupVpcAssociationsRequest(SdkBaseModel):
    action: Literal["DescribeSecurityGroupVpcAssociations"] = Field(
        default="DescribeSecurityGroupVpcAssociations", alias="Action"
    )
    version: Literal["2016-11-15"] = Field(default="2016-11-15", alias="Version")
    filters: Optional[list[Filter]] = Field(default=UNSET, alias="Filters")
    """Security group VPC association filters. group-id: The security group ID. group-owner-id: The group owner ID.
    state: The state of the association. vpc-id: The ID of the associated VPC. vpc-owner-id: The account ID of the VPC
    owner."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """The token returned from a previous paginated request. Pagination continues from the end of the items returned by
    the previous request."""

    max_results: Optional[int] = Field(default=UNSET, alias="MaxResults")
    """The maximum number of items to return for this request. To get the next page of items, make another request with
    the token returned in the output. For more information, see Pagination."""

    dry_run: Optional[bool] = Field(default=UNSET, alias="DryRun")
    """Checks whether you have the required permissions for the action, without actually making the request, and
    provides an error response. If you have the required permissions, the error response is DryRunOperation. Otherwise,
    it is UnauthorizedOperation."""


class ActionDescribeSecurityGroupVpcAssociationsRequestDict(TypedDict):
    action: Literal["DescribeSecurityGroupVpcAssociations"]
    version: Literal["2016-11-15"]
    filters: NotRequired[list[FilterDict]]
    next_token: NotRequired[str]
    max_results: NotRequired[int]
    dry_run: NotRequired[bool]
