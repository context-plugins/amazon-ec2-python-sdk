from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .tag_specification import TagSpecification, TagSpecificationDict


class ActionStartNetworkInsightsAccessScopeAnalysisRequest(SdkBaseModel):
    action: Literal["StartNetworkInsightsAccessScopeAnalysis"] = Field(
        default="StartNetworkInsightsAccessScopeAnalysis", alias="Action"
    )
    version: Literal["2016-11-15"] = Field(default="2016-11-15", alias="Version")
    network_insights_access_scope_id: str = Field(alias="NetworkInsightsAccessScopeId")
    """The ID of the Network Access Scope."""

    dry_run: Optional[bool] = Field(default=UNSET, alias="DryRun")
    """Checks whether you have the required permissions for the action, without actually making the request, and
    provides an error response. If you have the required permissions, the error response is DryRunOperation. Otherwise,
    it is UnauthorizedOperation."""

    tag_specifications: Optional[list[TagSpecification]] = Field(default=UNSET, alias="TagSpecifications")
    """The tags to apply."""

    client_token: str = Field(alias="ClientToken")
    """Unique, case-sensitive identifier that you provide to ensure the idempotency of the request. For more
    information, see How to ensure idempotency."""


class ActionStartNetworkInsightsAccessScopeAnalysisRequestDict(TypedDict):
    action: Literal["StartNetworkInsightsAccessScopeAnalysis"]
    version: Literal["2016-11-15"]
    network_insights_access_scope_id: str
    dry_run: NotRequired[bool]
    tag_specifications: NotRequired[list[TagSpecificationDict]]
    client_token: str
