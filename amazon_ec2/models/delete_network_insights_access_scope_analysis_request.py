from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class DeleteNetworkInsightsAccessScopeAnalysisRequest(SdkBaseModel):
    network_insights_access_scope_analysis_id: str = Field(alias="NetworkInsightsAccessScopeAnalysisId")
    """The ID of the Network Access Scope analysis."""

    dry_run: Optional[bool] = Field(default=UNSET, alias="DryRun")
    """Checks whether you have the required permissions for the action, without actually making the request, and
    provides an error response. If you have the required permissions, the error response is DryRunOperation. Otherwise,
    it is UnauthorizedOperation."""


class DeleteNetworkInsightsAccessScopeAnalysisRequestDict(TypedDict):
    network_insights_access_scope_analysis_id: str
    dry_run: NotRequired[bool]
