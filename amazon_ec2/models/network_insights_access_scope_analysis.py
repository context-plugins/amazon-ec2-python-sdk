from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .enums.findings_found import FindingsFoundOrStr
from .enums.status_network_insights_access_scope_analysis import StatusNetworkInsightsAccessScopeAnalysisOrStr
from .tag_model import TagModel, TagModelDict


class NetworkInsightsAccessScopeAnalysis(SdkBaseModel):
    network_insights_access_scope_analysis_id: Optional[str] = Field(
        default=UNSET, alias="NetworkInsightsAccessScopeAnalysisId"
    )
    """The ID of the Network Access Scope analysis."""

    network_insights_access_scope_analysis_arn: Optional[str] = Field(
        default=UNSET, alias="NetworkInsightsAccessScopeAnalysisArn"
    )
    """The Amazon Resource Name (ARN) of the Network Access Scope analysis."""

    network_insights_access_scope_id: Optional[str] = Field(default=UNSET, alias="NetworkInsightsAccessScopeId")
    """The ID of the Network Access Scope."""

    status: Optional[StatusNetworkInsightsAccessScopeAnalysisOrStr] = Field(default=UNSET, alias="Status")
    """The status."""

    status_message: Optional[str] = Field(default=UNSET, alias="StatusMessage")
    """The status message."""

    warning_message: Optional[str] = Field(default=UNSET, alias="WarningMessage")
    """The warning message."""

    start_date: Optional[RFC3339DateTime] = Field(default=UNSET, alias="StartDate")
    """The analysis start date."""

    end_date: Optional[RFC3339DateTime] = Field(default=UNSET, alias="EndDate")
    """The analysis end date."""

    findings_found: Optional[FindingsFoundOrStr] = Field(default=UNSET, alias="FindingsFound")
    """Indicates whether there are findings."""

    analyzed_eni_count: Optional[int] = Field(default=UNSET, alias="AnalyzedEniCount")
    """The number of network interfaces analyzed."""

    tags: Optional[list[TagModel]] = Field(default=UNSET, alias="Tags")
    """The tags."""


class NetworkInsightsAccessScopeAnalysisDict(TypedDict):
    network_insights_access_scope_analysis_id: NotRequired[str]
    network_insights_access_scope_analysis_arn: NotRequired[str]
    network_insights_access_scope_id: NotRequired[str]
    status: NotRequired[StatusNetworkInsightsAccessScopeAnalysisOrStr]
    status_message: NotRequired[str]
    warning_message: NotRequired[str]
    start_date: NotRequired[RFC3339DateTime]
    end_date: NotRequired[RFC3339DateTime]
    findings_found: NotRequired[FindingsFoundOrStr]
    analyzed_eni_count: NotRequired[int]
    tags: NotRequired[list[TagModelDict]]
