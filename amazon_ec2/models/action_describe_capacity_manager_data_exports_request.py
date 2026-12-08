from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .filter import Filter, FilterDict


class ActionDescribeCapacityManagerDataExportsRequest(SdkBaseModel):
    action: Literal["DescribeCapacityManagerDataExports"] = Field(
        default="DescribeCapacityManagerDataExports", alias="Action"
    )
    version: Literal["2016-11-15"] = Field(default="2016-11-15", alias="Version")
    capacity_manager_data_export_ids: Optional[list[str]] = Field(default=UNSET, alias="CapacityManagerDataExportIds")
    """The IDs of the data export configurations to describe. If not specified, all export configurations are
    returned."""

    max_results: Optional[int] = Field(default=UNSET, alias="MaxResults")
    """The maximum number of results to return in a single call. If not specified, up to 1000 results are returned."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """The token for the next page of results. Use this value in a subsequent call to retrieve additional results."""

    dry_run: Optional[bool] = Field(default=UNSET, alias="DryRun")
    """Checks whether you have the required permissions for the action, without actually making the request, and
    provides an error response. If you have the required permissions, the error response is DryRunOperation. Otherwise,
    it is UnauthorizedOperation."""

    filters: Optional[list[Filter]] = Field(default=UNSET, alias="Filters")
    """One or more filters to narrow the results. Supported filters include export status, creation date, and S3 bucket
    name."""


class ActionDescribeCapacityManagerDataExportsRequestDict(TypedDict):
    action: Literal["DescribeCapacityManagerDataExports"]
    version: Literal["2016-11-15"]
    capacity_manager_data_export_ids: NotRequired[list[str]]
    max_results: NotRequired[int]
    next_token: NotRequired[str]
    dry_run: NotRequired[bool]
    filters: NotRequired[list[FilterDict]]
