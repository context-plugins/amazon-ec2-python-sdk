from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .filter import Filter, FilterDict


class ActionDescribeNetworkInsightsAccessScopeAnalysesRequest(SdkBaseModel):
    action: Literal["DescribeNetworkInsightsAccessScopeAnalyses"] = Field(
        default="DescribeNetworkInsightsAccessScopeAnalyses", alias="Action"
    )
    version: Literal["2016-11-15"] = Field(default="2016-11-15", alias="Version")
    network_insights_access_scope_analysis_ids: Optional[list[str]] = Field(
        default=UNSET, alias="NetworkInsightsAccessScopeAnalysisIds"
    )
    """The IDs of the Network Access Scope analyses."""

    network_insights_access_scope_id: Optional[str] = Field(default=UNSET, alias="NetworkInsightsAccessScopeId")
    """The ID of the Network Access Scope."""

    analysis_start_time_begin: Optional[RFC3339DateTime] = Field(default=UNSET, alias="AnalysisStartTimeBegin")
    """Filters the results based on the start time. The analysis must have started on or after this time."""

    analysis_start_time_end: Optional[RFC3339DateTime] = Field(default=UNSET, alias="AnalysisStartTimeEnd")
    """Filters the results based on the start time. The analysis must have started on or before this time."""

    filters: Optional[list[Filter]] = Field(default=UNSET, alias="Filters")
    """There are no supported filters."""

    max_results: Optional[int] = Field(default=UNSET, alias="MaxResults")
    """The maximum number of results to return with a single call. To retrieve the remaining results, make another call
    with the returned nextToken value."""

    dry_run: Optional[bool] = Field(default=UNSET, alias="DryRun")
    """Checks whether you have the required permissions for the action, without actually making the request, and
    provides an error response. If you have the required permissions, the error response is DryRunOperation. Otherwise,
    it is UnauthorizedOperation."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """The token for the next page of results."""


class ActionDescribeNetworkInsightsAccessScopeAnalysesRequestDict(TypedDict):
    action: Literal["DescribeNetworkInsightsAccessScopeAnalyses"]
    version: Literal["2016-11-15"]
    network_insights_access_scope_analysis_ids: NotRequired[list[str]]
    network_insights_access_scope_id: NotRequired[str]
    analysis_start_time_begin: NotRequired[RFC3339DateTime]
    analysis_start_time_end: NotRequired[RFC3339DateTime]
    filters: NotRequired[list[FilterDict]]
    max_results: NotRequired[int]
    dry_run: NotRequired[bool]
    next_token: NotRequired[str]
