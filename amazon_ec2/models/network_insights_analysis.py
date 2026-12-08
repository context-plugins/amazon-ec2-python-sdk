from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .alternate_path_hint import AlternatePathHint, AlternatePathHintDict
from .enums.status_network_insights_analysis import StatusNetworkInsightsAnalysisOrStr
from .explanation import Explanation, ExplanationDict
from .path_component import PathComponent, PathComponentDict
from .tag_model import TagModel, TagModelDict


class NetworkInsightsAnalysis(SdkBaseModel):
    network_insights_analysis_id: Optional[str] = Field(default=UNSET, alias="NetworkInsightsAnalysisId")
    """The ID of the network insights analysis."""

    network_insights_analysis_arn: Optional[str] = Field(default=UNSET, alias="NetworkInsightsAnalysisArn")
    """The Amazon Resource Name (ARN) of the network insights analysis."""

    network_insights_path_id: Optional[str] = Field(default=UNSET, alias="NetworkInsightsPathId")
    """The ID of the path."""

    additional_accounts: Optional[list[str]] = Field(default=UNSET, alias="AdditionalAccounts")
    """The member accounts that contain resources that the path can traverse."""

    filter_in_arns: Optional[list[str]] = Field(default=UNSET, alias="FilterInArns")
    """The Amazon Resource Names (ARN) of the resources that the path must traverse."""

    filter_out_arns: Optional[list[str]] = Field(default=UNSET, alias="FilterOutArns")
    """The Amazon Resource Names (ARN) of the resources that the path must ignore."""

    start_date: Optional[RFC3339DateTime] = Field(default=UNSET, alias="StartDate")
    """The time the analysis started."""

    status: Optional[StatusNetworkInsightsAnalysisOrStr] = Field(default=UNSET, alias="Status")
    """The status of the network insights analysis."""

    status_message: Optional[str] = Field(default=UNSET, alias="StatusMessage")
    """The status message, if the status is failed."""

    warning_message: Optional[str] = Field(default=UNSET, alias="WarningMessage")
    """The warning message."""

    network_path_found: Optional[bool] = Field(default=UNSET, alias="NetworkPathFound")
    """Indicates whether the destination is reachable from the source."""

    forward_path_components: Optional[list[PathComponent]] = Field(default=UNSET, alias="ForwardPathComponents")
    """The components in the path from source to destination."""

    return_path_components: Optional[list[PathComponent]] = Field(default=UNSET, alias="ReturnPathComponents")
    """The components in the path from destination to source."""

    explanations: Optional[list[Explanation]] = Field(default=UNSET, alias="Explanations")
    """The explanations. For more information, see Reachability Analyzer explanation codes."""

    alternate_path_hints: Optional[list[AlternatePathHint]] = Field(default=UNSET, alias="AlternatePathHints")
    """Potential intermediate components."""

    suggested_accounts: Optional[list[str]] = Field(default=UNSET, alias="SuggestedAccounts")
    """Potential intermediate accounts."""

    tags: Optional[list[TagModel]] = Field(default=UNSET, alias="Tags")
    """The tags."""


class NetworkInsightsAnalysisDict(TypedDict):
    network_insights_analysis_id: NotRequired[str]
    network_insights_analysis_arn: NotRequired[str]
    network_insights_path_id: NotRequired[str]
    additional_accounts: NotRequired[list[str]]
    filter_in_arns: NotRequired[list[str]]
    filter_out_arns: NotRequired[list[str]]
    start_date: NotRequired[RFC3339DateTime]
    status: NotRequired[StatusNetworkInsightsAnalysisOrStr]
    status_message: NotRequired[str]
    warning_message: NotRequired[str]
    network_path_found: NotRequired[bool]
    forward_path_components: NotRequired[list[PathComponentDict]]
    return_path_components: NotRequired[list[PathComponentDict]]
    explanations: NotRequired[list[ExplanationDict]]
    alternate_path_hints: NotRequired[list[AlternatePathHintDict]]
    suggested_accounts: NotRequired[list[str]]
    tags: NotRequired[list[TagModelDict]]
