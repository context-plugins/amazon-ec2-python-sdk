from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ActionDescribeStaleSecurityGroupsRequest(SdkBaseModel):
    action: Literal["DescribeStaleSecurityGroups"] = Field(default="DescribeStaleSecurityGroups", alias="Action")
    version: Literal["2016-11-15"] = Field(default="2016-11-15", alias="Version")
    dry_run: Optional[bool] = Field(default=UNSET, alias="DryRun")
    """Checks whether you have the required permissions for the action, without actually making the request, and
    provides an error response. If you have the required permissions, the error response is DryRunOperation. Otherwise,
    it is UnauthorizedOperation."""

    max_results: Optional[int] = Field(default=UNSET, alias="MaxResults")
    """The maximum number of items to return for this request. To get the next page of items, make another request with
    the token returned in the output. For more information, see Pagination."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """The token returned from a previous paginated request. Pagination continues from the end of the items returned by
    the previous request."""

    vpc_id: str = Field(alias="VpcId")
    """The ID of the VPC."""


class ActionDescribeStaleSecurityGroupsRequestDict(TypedDict):
    action: Literal["DescribeStaleSecurityGroups"]
    version: Literal["2016-11-15"]
    dry_run: NotRequired[bool]
    max_results: NotRequired[int]
    next_token: NotRequired[str]
    vpc_id: str
