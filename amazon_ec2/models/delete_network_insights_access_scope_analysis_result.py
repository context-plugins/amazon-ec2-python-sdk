from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class DeleteNetworkInsightsAccessScopeAnalysisResult(SdkBaseModel):
    network_insights_access_scope_analysis_id: Optional[str] = Field(
        default=UNSET, alias="NetworkInsightsAccessScopeAnalysisId"
    )
    """The ID of the Network Access Scope analysis."""


class DeleteNetworkInsightsAccessScopeAnalysisResultDict(TypedDict):
    network_insights_access_scope_analysis_id: NotRequired[str]
