from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .path_component import PathComponent, PathComponentDict


class AccessScopeAnalysisFinding(SdkBaseModel):
    network_insights_access_scope_analysis_id: Optional[str] = Field(
        default=UNSET, alias="NetworkInsightsAccessScopeAnalysisId"
    )
    """The ID of the Network Access Scope analysis."""

    network_insights_access_scope_id: Optional[str] = Field(default=UNSET, alias="NetworkInsightsAccessScopeId")
    """The ID of the Network Access Scope."""

    finding_id: Optional[str] = Field(default=UNSET, alias="FindingId")
    """The ID of the finding."""

    finding_components: Optional[list[PathComponent]] = Field(default=UNSET, alias="FindingComponents")
    """The finding components."""


class AccessScopeAnalysisFindingDict(TypedDict):
    network_insights_access_scope_analysis_id: NotRequired[str]
    network_insights_access_scope_id: NotRequired[str]
    finding_id: NotRequired[str]
    finding_components: NotRequired[list[PathComponentDict]]
