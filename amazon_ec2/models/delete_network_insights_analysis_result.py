from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class DeleteNetworkInsightsAnalysisResult(SdkBaseModel):
    network_insights_analysis_id: Optional[str] = Field(default=UNSET, alias="NetworkInsightsAnalysisId")
    """The ID of the network insights analysis."""


class DeleteNetworkInsightsAnalysisResultDict(TypedDict):
    network_insights_analysis_id: NotRequired[str]
