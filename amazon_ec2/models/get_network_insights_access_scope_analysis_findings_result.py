from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .access_scope_analysis_finding import AccessScopeAnalysisFinding, AccessScopeAnalysisFindingDict
from .enums.analysis_status import AnalysisStatusOrStr


class GetNetworkInsightsAccessScopeAnalysisFindingsResult(SdkBaseModel):
    network_insights_access_scope_analysis_id: Optional[str] = Field(
        default=UNSET, alias="NetworkInsightsAccessScopeAnalysisId"
    )
    """The ID of the Network Access Scope analysis."""

    analysis_status: Optional[AnalysisStatusOrStr] = Field(default=UNSET, alias="AnalysisStatus")
    """The status of Network Access Scope Analysis."""

    analysis_findings: Optional[list[AccessScopeAnalysisFinding]] = Field(default=UNSET, alias="AnalysisFindings")
    """The findings associated with Network Access Scope Analysis."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """The token to use to retrieve the next page of results. This value is null when there are no more results to
    return."""


class GetNetworkInsightsAccessScopeAnalysisFindingsResultDict(TypedDict):
    network_insights_access_scope_analysis_id: NotRequired[str]
    analysis_status: NotRequired[AnalysisStatusOrStr]
    analysis_findings: NotRequired[list[AccessScopeAnalysisFindingDict]]
    next_token: NotRequired[str]
