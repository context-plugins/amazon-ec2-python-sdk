from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .filter import Filter, FilterDict


class ActionDescribeNetworkInsightsPathsRequest(SdkBaseModel):
    action: Literal["DescribeNetworkInsightsPaths"] = Field(default="DescribeNetworkInsightsPaths", alias="Action")
    version: Literal["2016-11-15"] = Field(default="2016-11-15", alias="Version")
    network_insights_path_ids: Optional[list[str]] = Field(default=UNSET, alias="NetworkInsightsPathIds")
    """The IDs of the paths."""

    filters: Optional[list[Filter]] = Field(default=UNSET, alias="Filters")
    """The filters. The following are the possible values: destination - The ID of the resource.
    filter-at-source.source-address - The source IPv4 address at the source. filter-at-source.source-port-range - The
    source port range at the source. filter-at-source.destination-address - The destination IPv4 address at the source.
    filter-at-source.destination-port-range - The destination port range at the source.
    filter-at-destination.source-address - The source IPv4 address at the destination.
    filter-at-destination.source-port-range - The source port range at the destination. filter-at-destination.destina"""

    max_results: Optional[int] = Field(default=UNSET, alias="MaxResults")
    """The maximum number of results to return with a single call. To retrieve the remaining results, make another call
    with the returned nextToken value."""

    dry_run: Optional[bool] = Field(default=UNSET, alias="DryRun")
    """Checks whether you have the required permissions for the action, without actually making the request, and
    provides an error response. If you have the required permissions, the error response is DryRunOperation. Otherwise,
    it is UnauthorizedOperation."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """The token for the next page of results."""


class ActionDescribeNetworkInsightsPathsRequestDict(TypedDict):
    action: Literal["DescribeNetworkInsightsPaths"]
    version: Literal["2016-11-15"]
    network_insights_path_ids: NotRequired[list[str]]
    filters: NotRequired[list[FilterDict]]
    max_results: NotRequired[int]
    dry_run: NotRequired[bool]
    next_token: NotRequired[str]
