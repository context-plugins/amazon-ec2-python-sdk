from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class DeleteNetworkInsightsAccessScopeResult(SdkBaseModel):
    network_insights_access_scope_id: Optional[str] = Field(default=UNSET, alias="NetworkInsightsAccessScopeId")
    """The ID of the Network Access Scope."""


class DeleteNetworkInsightsAccessScopeResultDict(TypedDict):
    network_insights_access_scope_id: NotRequired[str]
