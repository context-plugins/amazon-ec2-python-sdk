from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .network_insights_access_scope_analysis import (
    NetworkInsightsAccessScopeAnalysis,
    NetworkInsightsAccessScopeAnalysisDict,
)


class StartNetworkInsightsAccessScopeAnalysisResult(SdkBaseModel):
    network_insights_access_scope_analysis: Optional[NetworkInsightsAccessScopeAnalysis] = Field(
        default=UNSET, alias="NetworkInsightsAccessScopeAnalysis"
    )


class StartNetworkInsightsAccessScopeAnalysisResultDict(TypedDict):
    network_insights_access_scope_analysis: NotRequired[NetworkInsightsAccessScopeAnalysisDict]
