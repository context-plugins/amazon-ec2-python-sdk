from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .filter import Filter, FilterDict


class ActionDescribeInstanceSqlHaHistoryStatesRequest(SdkBaseModel):
    action: Literal["DescribeInstanceSqlHaHistoryStates"] = Field(
        default="DescribeInstanceSqlHaHistoryStates", alias="Action"
    )
    version: Literal["2016-11-15"] = Field(default="2016-11-15", alias="Version")
    instance_ids: Optional[list[str]] = Field(default=UNSET, alias="InstanceIds")
    """The IDs of the SQL Server High Availability instances to describe. If omitted, the API returns historical states
    for all SQL Server High Availability instances."""

    start_time: Optional[RFC3339DateTime] = Field(default=UNSET, alias="StartTime")
    """The start data and time of the period for which to get the historical SQL Server High Availability states. If
    omitted, the API returns all available historical states. Timezone: UTC Format: YYYY-MM-DDThh:mm:ss.sssZ"""

    end_time: Optional[RFC3339DateTime] = Field(default=UNSET, alias="EndTime")
    """The end data and time of the period for which to get historical SQL Server High Availability states. If omitted,
    the API returns historical states up to the current date and time. Timezone: UTC Format: YYYY-MM-DDThh:mm:ss.sssZ"""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """The token to use to retrieve the next page of results."""

    max_results: Optional[int] = Field(default=UNSET, alias="MaxResults")
    """The maximum number of results to return for the request in a single page. The remaining results can be seen by
    sending another request with the returned nextToken value."""

    filters: Optional[list[Filter]] = Field(default=UNSET, alias="Filters")
    """One or more filters to apply to the results. Supported filters include: tag: - The tag key and value pair
    assigned to the instance. For example, to find all instances tagged with Owner:TeamA, specify tag:Owner for the
    filter name and TeamA for the filter value. tag-key - The tag key assigned to the instance. haStatus - The SQL
    Server High Availability status of the SQL Server High Availability instance (processing | active | standby |
    invalid). sqlServerLicenseUsage - The license type for the SQL Server license (full | waived)."""

    dry_run: Optional[bool] = Field(default=UNSET, alias="DryRun")
    """Checks whether you have the required permissions for the action, without actually making the request, and
    provides an error response. If you have the required permissions, the error response is DryRunOperation. Otherwise,
    it is UnauthorizedOperation."""


class ActionDescribeInstanceSqlHaHistoryStatesRequestDict(TypedDict):
    action: Literal["DescribeInstanceSqlHaHistoryStates"]
    version: Literal["2016-11-15"]
    instance_ids: NotRequired[list[str]]
    start_time: NotRequired[RFC3339DateTime]
    end_time: NotRequired[RFC3339DateTime]
    next_token: NotRequired[str]
    max_results: NotRequired[int]
    filters: NotRequired[list[FilterDict]]
    dry_run: NotRequired[bool]
