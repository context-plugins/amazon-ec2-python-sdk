from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .tag_specification import TagSpecification, TagSpecificationDict


class ActionStartNetworkInsightsAnalysisRequest(SdkBaseModel):
    action: Literal["StartNetworkInsightsAnalysis"] = Field(default="StartNetworkInsightsAnalysis", alias="Action")
    version: Literal["2016-11-15"] = Field(default="2016-11-15", alias="Version")
    network_insights_path_id: str = Field(alias="NetworkInsightsPathId")
    """The ID of the path."""

    additional_accounts: Optional[list[str]] = Field(default=UNSET, alias="AdditionalAccounts")
    """The member accounts that contain resources that the path can traverse."""

    filter_in_arns: Optional[list[str]] = Field(default=UNSET, alias="FilterInArns")
    """The Amazon Resource Names (ARN) of the resources that the path must traverse."""

    filter_out_arns: Optional[list[str]] = Field(default=UNSET, alias="FilterOutArns")
    """The Amazon Resource Names (ARN) of the resources that the path will ignore."""

    dry_run: Optional[bool] = Field(default=UNSET, alias="DryRun")
    """Checks whether you have the required permissions for the action, without actually making the request, and
    provides an error response. If you have the required permissions, the error response is DryRunOperation. Otherwise,
    it is UnauthorizedOperation."""

    tag_specifications: Optional[list[TagSpecification]] = Field(default=UNSET, alias="TagSpecifications")
    """The tags to apply."""

    client_token: str = Field(alias="ClientToken")
    """Unique, case-sensitive identifier that you provide to ensure the idempotency of the request. For more
    information, see How to ensure idempotency."""


class ActionStartNetworkInsightsAnalysisRequestDict(TypedDict):
    action: Literal["StartNetworkInsightsAnalysis"]
    version: Literal["2016-11-15"]
    network_insights_path_id: str
    additional_accounts: NotRequired[list[str]]
    filter_in_arns: NotRequired[list[str]]
    filter_out_arns: NotRequired[list[str]]
    dry_run: NotRequired[bool]
    tag_specifications: NotRequired[list[TagSpecificationDict]]
    client_token: str
