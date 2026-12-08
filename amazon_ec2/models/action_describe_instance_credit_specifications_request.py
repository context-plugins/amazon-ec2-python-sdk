from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .filter import Filter, FilterDict


class ActionDescribeInstanceCreditSpecificationsRequest(SdkBaseModel):
    action: Literal["DescribeInstanceCreditSpecifications"] = Field(
        default="DescribeInstanceCreditSpecifications", alias="Action"
    )
    version: Literal["2016-11-15"] = Field(default="2016-11-15", alias="Version")
    dry_run: Optional[bool] = Field(default=UNSET, alias="DryRun")
    """Checks whether you have the required permissions for the operation, without actually making the request, and
    provides an error response. If you have the required permissions, the error response is DryRunOperation. Otherwise,
    it is UnauthorizedOperation."""

    filters: Optional[list[Filter]] = Field(default=UNSET, alias="Filters")
    """The filters. instance-id - The ID of the instance."""

    instance_ids: Optional[list[str]] = Field(default=UNSET, alias="InstanceIds")
    """The instance IDs. Default: Describes all your instances. Constraints: Maximum 1000 explicitly specified instance
    IDs."""

    max_results: Optional[int] = Field(default=UNSET, alias="MaxResults")
    """The maximum number of items to return for this request. To get the next page of items, make another request with
    the token returned in the output. For more information, see Pagination. You cannot specify this parameter and the
    instance IDs parameter in the same call."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """The token returned from a previous paginated request. Pagination continues from the end of the items returned by
    the previous request."""


class ActionDescribeInstanceCreditSpecificationsRequestDict(TypedDict):
    action: Literal["DescribeInstanceCreditSpecifications"]
    version: Literal["2016-11-15"]
    dry_run: NotRequired[bool]
    filters: NotRequired[list[FilterDict]]
    instance_ids: NotRequired[list[str]]
    max_results: NotRequired[int]
    next_token: NotRequired[str]
