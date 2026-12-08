from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class GetNetworkInsightsAccessScopeContentRequest(SdkBaseModel):
    network_insights_access_scope_id: str = Field(alias="NetworkInsightsAccessScopeId")
    """The ID of the Network Access Scope."""

    dry_run: Optional[bool] = Field(default=UNSET, alias="DryRun")
    """Checks whether you have the required permissions for the action, without actually making the request, and
    provides an error response. If you have the required permissions, the error response is DryRunOperation. Otherwise,
    it is UnauthorizedOperation."""


class GetNetworkInsightsAccessScopeContentRequestDict(TypedDict):
    network_insights_access_scope_id: str
    dry_run: NotRequired[bool]
