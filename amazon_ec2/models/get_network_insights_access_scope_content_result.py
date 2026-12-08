from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .network_insights_access_scope_content import (
    NetworkInsightsAccessScopeContent,
    NetworkInsightsAccessScopeContentDict,
)


class GetNetworkInsightsAccessScopeContentResult(SdkBaseModel):
    network_insights_access_scope_content: Optional[NetworkInsightsAccessScopeContent] = Field(
        default=UNSET, alias="NetworkInsightsAccessScopeContent"
    )


class GetNetworkInsightsAccessScopeContentResultDict(TypedDict):
    network_insights_access_scope_content: NotRequired[NetworkInsightsAccessScopeContentDict]
