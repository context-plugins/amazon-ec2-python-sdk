from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ActionGetNetworkInsightsAccessScopeAnalysisFindingsRequest(SdkBaseModel):
    action: Literal["GetNetworkInsightsAccessScopeAnalysisFindings"] = Field(
        default="GetNetworkInsightsAccessScopeAnalysisFindings", alias="Action"
    )
    version: Literal["2016-11-15"] = Field(default="2016-11-15", alias="Version")
    network_insights_access_scope_analysis_id: str = Field(alias="NetworkInsightsAccessScopeAnalysisId")
    """The ID of the Network Access Scope analysis."""

    max_results: Optional[int] = Field(default=UNSET, alias="MaxResults")
    """The maximum number of results to return with a single call. To retrieve the remaining results, make another call
    with the returned nextToken value."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """The token for the next page of results."""

    dry_run: Optional[bool] = Field(default=UNSET, alias="DryRun")
    """Checks whether you have the required permissions for the action, without actually making the request, and
    provides an error response. If you have the required permissions, the error response is DryRunOperation. Otherwise,
    it is UnauthorizedOperation."""


class ActionGetNetworkInsightsAccessScopeAnalysisFindingsRequestDict(TypedDict):
    action: Literal["GetNetworkInsightsAccessScopeAnalysisFindings"]
    version: Literal["2016-11-15"]
    network_insights_access_scope_analysis_id: str
    max_results: NotRequired[int]
    next_token: NotRequired[str]
    dry_run: NotRequired[bool]
