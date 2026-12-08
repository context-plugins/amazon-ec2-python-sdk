from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .filter import Filter, FilterDict


class ActionDescribeStoreImageTasksRequest(SdkBaseModel):
    action: Literal["DescribeStoreImageTasks"] = Field(default="DescribeStoreImageTasks", alias="Action")
    version: Literal["2016-11-15"] = Field(default="2016-11-15", alias="Version")
    image_ids: Optional[list[str]] = Field(default=UNSET, alias="ImageIds")
    """The AMI IDs for which to show progress. Up to 20 AMI IDs can be included in a request."""

    dry_run: Optional[bool] = Field(default=UNSET, alias="DryRun")
    """Checks whether you have the required permissions for the action, without actually making the request, and
    provides an error response. If you have the required permissions, the error response is DryRunOperation. Otherwise,
    it is UnauthorizedOperation."""

    filters: Optional[list[Filter]] = Field(default=UNSET, alias="Filters")
    """The filters. task-state - Returns tasks in a certain state (InProgress | Completed | Failed) bucket - Returns
    task information for tasks that targeted a specific bucket. For the filter value, specify the bucket name. When you
    specify the ImageIds parameter, any filters that you specify are ignored. To use the filters, you must remove the
    ImageIds parameter."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """The token returned from a previous paginated request. Pagination continues from the end of the items returned by
    the previous request."""

    max_results: Optional[int] = Field(default=UNSET, alias="MaxResults")
    """The maximum number of items to return for this request. To get the next page of items, make another request with
    the token returned in the output. For more information, see Pagination. You cannot specify this parameter and the
    ImageIds parameter in the same call."""


class ActionDescribeStoreImageTasksRequestDict(TypedDict):
    action: Literal["DescribeStoreImageTasks"]
    version: Literal["2016-11-15"]
    image_ids: NotRequired[list[str]]
    dry_run: NotRequired[bool]
    filters: NotRequired[list[FilterDict]]
    next_token: NotRequired[str]
    max_results: NotRequired[int]
