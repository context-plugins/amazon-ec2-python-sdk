from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .network_insights_access_scope import NetworkInsightsAccessScope, NetworkInsightsAccessScopeDict


class DescribeNetworkInsightsAccessScopesResult(SdkBaseModel):
    network_insights_access_scopes: Optional[list[NetworkInsightsAccessScope]] = Field(
        default=UNSET, alias="NetworkInsightsAccessScopes"
    )
    """The Network Access Scopes."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """The token to use to retrieve the next page of results. This value is null when there are no more results to
    return."""


class DescribeNetworkInsightsAccessScopesResultDict(TypedDict):
    network_insights_access_scopes: NotRequired[list[NetworkInsightsAccessScopeDict]]
    next_token: NotRequired[str]
