from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .network_insights_analysis import NetworkInsightsAnalysis, NetworkInsightsAnalysisDict


class DescribeNetworkInsightsAnalysesResult(SdkBaseModel):
    network_insights_analyses: Optional[list[NetworkInsightsAnalysis]] = Field(
        default=UNSET, alias="NetworkInsightsAnalyses"
    )
    """Information about the network insights analyses."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """The token to use to retrieve the next page of results. This value is null when there are no more results to
    return."""


class DescribeNetworkInsightsAnalysesResultDict(TypedDict):
    network_insights_analyses: NotRequired[list[NetworkInsightsAnalysisDict]]
    next_token: NotRequired[str]
