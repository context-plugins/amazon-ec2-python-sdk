from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .filter import Filter, FilterDict


class ActionDescribeInstanceSqlHaStatesRequest(SdkBaseModel):
    action: Literal["DescribeInstanceSqlHaStates"] = Field(default="DescribeInstanceSqlHaStates", alias="Action")
    version: Literal["2016-11-15"] = Field(default="2016-11-15", alias="Version")
    instance_ids: Optional[list[str]] = Field(default=UNSET, alias="InstanceIds")
    """The IDs of the SQL Server High Availability instances to describe. If omitted, the API returns SQL Server High
    Availability states for all SQL Server High Availability instances."""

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


class ActionDescribeInstanceSqlHaStatesRequestDict(TypedDict):
    action: Literal["DescribeInstanceSqlHaStates"]
    version: Literal["2016-11-15"]
    instance_ids: NotRequired[list[str]]
    next_token: NotRequired[str]
    max_results: NotRequired[int]
    filters: NotRequired[list[FilterDict]]
    dry_run: NotRequired[bool]
