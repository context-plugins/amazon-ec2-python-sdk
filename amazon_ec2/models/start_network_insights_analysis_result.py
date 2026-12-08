from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .network_insights_analysis import NetworkInsightsAnalysis, NetworkInsightsAnalysisDict


class StartNetworkInsightsAnalysisResult(SdkBaseModel):
    network_insights_analysis: Optional[NetworkInsightsAnalysis] = Field(default=UNSET, alias="NetworkInsightsAnalysis")


class StartNetworkInsightsAnalysisResultDict(TypedDict):
    network_insights_analysis: NotRequired[NetworkInsightsAnalysisDict]
