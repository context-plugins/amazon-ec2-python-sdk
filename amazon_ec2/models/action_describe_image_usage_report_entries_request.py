from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .filter import Filter, FilterDict


class ActionDescribeImageUsageReportEntriesRequest(SdkBaseModel):
    action: Literal["DescribeImageUsageReportEntries"] = Field(
        default="DescribeImageUsageReportEntries", alias="Action"
    )
    version: Literal["2016-11-15"] = Field(default="2016-11-15", alias="Version")
    image_ids: Optional[list[str]] = Field(default=UNSET, alias="ImageIds")
    """The IDs of the images for filtering the report entries. If specified, only report entries containing these images
    are returned."""

    report_ids: Optional[list[str]] = Field(default=UNSET, alias="ReportIds")
    """The IDs of the usage reports."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """The token returned from a previous paginated request. Pagination continues from the end of the items returned by
    the previous request."""

    filters: Optional[list[Filter]] = Field(default=UNSET, alias="Filters")
    """The filters. account-id - A 12-digit Amazon Web Services account ID. creation-time - The time when the report was
    created, in the ISO 8601 format in the UTC time zone (YYYY-MM-DDThh:mm:ss.sssZ), for example,
    2025-11-29T11:04:43.305Z. You can use a wildcard (*), for example, 2025-11-29T*, which matches an entire day.
    resource-type - The resource type (ec2:Instance | ec2:LaunchTemplate)."""

    dry_run: Optional[bool] = Field(default=UNSET, alias="DryRun")
    """Checks whether you have the required permissions for the action, without actually making the request, and
    provides an error response. If you have the required permissions, the error response is DryRunOperation. Otherwise,
    it is UnauthorizedOperation."""

    max_results: Optional[int] = Field(default=UNSET, alias="MaxResults")
    """The maximum number of items to return for this request. To get the next page of items, make another request with
    the token returned in the output. For more information, see Pagination."""


class ActionDescribeImageUsageReportEntriesRequestDict(TypedDict):
    action: Literal["DescribeImageUsageReportEntries"]
    version: Literal["2016-11-15"]
    image_ids: NotRequired[list[str]]
    report_ids: NotRequired[list[str]]
    next_token: NotRequired[str]
    filters: NotRequired[list[FilterDict]]
    dry_run: NotRequired[bool]
    max_results: NotRequired[int]
