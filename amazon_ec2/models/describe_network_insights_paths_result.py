from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .network_insights_path import NetworkInsightsPath, NetworkInsightsPathDict


class DescribeNetworkInsightsPathsResult(SdkBaseModel):
    network_insights_paths: Optional[list[NetworkInsightsPath]] = Field(default=UNSET, alias="NetworkInsightsPaths")
    """Information about the paths."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """The token to use to retrieve the next page of results. This value is null when there are no more results to
    return."""


class DescribeNetworkInsightsPathsResultDict(TypedDict):
    network_insights_paths: NotRequired[list[NetworkInsightsPathDict]]
    next_token: NotRequired[str]
