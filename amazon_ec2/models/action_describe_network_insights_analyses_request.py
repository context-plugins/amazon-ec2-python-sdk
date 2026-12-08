from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .filter import Filter, FilterDict


class ActionDescribeNetworkInsightsAnalysesRequest(SdkBaseModel):
    action: Literal["DescribeNetworkInsightsAnalyses"] = Field(
        default="DescribeNetworkInsightsAnalyses", alias="Action"
    )
    version: Literal["2016-11-15"] = Field(default="2016-11-15", alias="Version")
    network_insights_analysis_ids: Optional[list[str]] = Field(default=UNSET, alias="NetworkInsightsAnalysisIds")
    """The ID of the network insights analyses. You must specify either analysis IDs or a path ID."""

    network_insights_path_id: Optional[str] = Field(default=UNSET, alias="NetworkInsightsPathId")
    """The ID of the path. You must specify either a path ID or analysis IDs."""

    analysis_start_time: Optional[RFC3339DateTime] = Field(default=UNSET, alias="AnalysisStartTime")
    """The time when the network insights analyses started."""

    analysis_end_time: Optional[RFC3339DateTime] = Field(default=UNSET, alias="AnalysisEndTime")
    """The time when the network insights analyses ended."""

    filters: Optional[list[Filter]] = Field(default=UNSET, alias="Filters")
    """The filters. The following are the possible values: path-found - A Boolean value that indicates whether a
    feasible path is found. status - The status of the analysis (running | succeeded | failed)."""

    max_results: Optional[int] = Field(default=UNSET, alias="MaxResults")
    """The maximum number of results to return with a single call. To retrieve the remaining results, make another call
    with the returned nextToken value."""

    dry_run: Optional[bool] = Field(default=UNSET, alias="DryRun")
    """Checks whether you have the required permissions for the action, without actually making the request, and
    provides an error response. If you have the required permissions, the error response is DryRunOperation. Otherwise,
    it is UnauthorizedOperation."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """The token for the next page of results."""


class ActionDescribeNetworkInsightsAnalysesRequestDict(TypedDict):
    action: Literal["DescribeNetworkInsightsAnalyses"]
    version: Literal["2016-11-15"]
    network_insights_analysis_ids: NotRequired[list[str]]
    network_insights_path_id: NotRequired[str]
    analysis_start_time: NotRequired[RFC3339DateTime]
    analysis_end_time: NotRequired[RFC3339DateTime]
    filters: NotRequired[list[FilterDict]]
    max_results: NotRequired[int]
    dry_run: NotRequired[bool]
    next_token: NotRequired[str]
