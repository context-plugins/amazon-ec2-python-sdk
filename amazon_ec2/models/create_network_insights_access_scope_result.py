from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .network_insights_access_scope import NetworkInsightsAccessScope, NetworkInsightsAccessScopeDict
from .network_insights_access_scope_content import (
    NetworkInsightsAccessScopeContent,
    NetworkInsightsAccessScopeContentDict,
)


class CreateNetworkInsightsAccessScopeResult(SdkBaseModel):
    network_insights_access_scope: Optional[NetworkInsightsAccessScope] = Field(
        default=UNSET, alias="NetworkInsightsAccessScope"
    )
    network_insights_access_scope_content: Optional[NetworkInsightsAccessScopeContent] = Field(
        default=UNSET, alias="NetworkInsightsAccessScopeContent"
    )


class CreateNetworkInsightsAccessScopeResultDict(TypedDict):
    network_insights_access_scope: NotRequired[NetworkInsightsAccessScopeDict]
    network_insights_access_scope_content: NotRequired[NetworkInsightsAccessScopeContentDict]
