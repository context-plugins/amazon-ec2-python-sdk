from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .filter import Filter, FilterDict


class ActionDescribeApplicationStatusChecksRequest(SdkBaseModel):
    action: Literal["DescribeApplicationStatusChecks"] = Field(
        default="DescribeApplicationStatusChecks", alias="Action"
    )
    version: Literal["2016-11-15"] = Field(default="2016-11-15", alias="Version")
    application_status_check_ids: Optional[list[str]] = Field(default=UNSET, alias="ApplicationStatusCheckIds")
    """The IDs of the application status checks to describe."""

    filters: Optional[list[Filter]] = Field(default=UNSET, alias="Filters")
    """The filters. aggregation – The aggregation setting. Valid values: included and excluded."""

    max_results: Optional[int] = Field(default=UNSET, alias="MaxResults")
    """The maximum number of items to return for this request. To get the next page of items, make another request with
    the token returned in the output. For more information, see Pagination."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """The token returned from a previous paginated request. Pagination continues from the end of the items returned by
    the previous request."""

    include_all: Optional[bool] = Field(default=UNSET, alias="IncludeAll")
    """Specifies whether to include recently deleted application status checks that remain available during the deletion
    grace period. If you omit this parameter or set it to false, the response includes only active checks."""

    dry_run: Optional[bool] = Field(default=UNSET, alias="DryRun")
    """Checks whether you have the required permissions for the operation, without actually making the request, and
    provides an error response. If you have the required permissions, the error response is DryRunOperation. Otherwise,
    it is UnauthorizedOperation."""


class ActionDescribeApplicationStatusChecksRequestDict(TypedDict):
    action: Literal["DescribeApplicationStatusChecks"]
    version: Literal["2016-11-15"]
    application_status_check_ids: NotRequired[list[str]]
    filters: NotRequired[list[FilterDict]]
    max_results: NotRequired[int]
    next_token: NotRequired[str]
    include_all: NotRequired[bool]
    dry_run: NotRequired[bool]
