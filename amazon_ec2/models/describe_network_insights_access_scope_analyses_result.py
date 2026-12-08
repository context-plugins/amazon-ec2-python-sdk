from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .network_insights_access_scope_analysis import (
    NetworkInsightsAccessScopeAnalysis,
    NetworkInsightsAccessScopeAnalysisDict,
)


class DescribeNetworkInsightsAccessScopeAnalysesResult(SdkBaseModel):
    network_insights_access_scope_analyses: Optional[list[NetworkInsightsAccessScopeAnalysis]] = Field(
        default=UNSET, alias="NetworkInsightsAccessScopeAnalyses"
    )
    """The Network Access Scope analyses."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """The token to use to retrieve the next page of results. This value is null when there are no more results to
    return."""


class DescribeNetworkInsightsAccessScopeAnalysesResultDict(TypedDict):
    network_insights_access_scope_analyses: NotRequired[list[NetworkInsightsAccessScopeAnalysisDict]]
    next_token: NotRequired[str]
