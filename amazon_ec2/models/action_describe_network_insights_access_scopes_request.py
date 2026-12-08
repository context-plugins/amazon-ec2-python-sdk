from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .filter import Filter, FilterDict


class ActionDescribeNetworkInsightsAccessScopesRequest(SdkBaseModel):
    action: Literal["DescribeNetworkInsightsAccessScopes"] = Field(
        default="DescribeNetworkInsightsAccessScopes", alias="Action"
    )
    version: Literal["2016-11-15"] = Field(default="2016-11-15", alias="Version")
    network_insights_access_scope_ids: Optional[list[str]] = Field(default=UNSET, alias="NetworkInsightsAccessScopeIds")
    """The IDs of the Network Access Scopes."""

    filters: Optional[list[Filter]] = Field(default=UNSET, alias="Filters")
    """There are no supported filters."""

    max_results: Optional[int] = Field(default=UNSET, alias="MaxResults")
    """The maximum number of results to return with a single call. To retrieve the remaining results, make another call
    with the returned nextToken value."""

    dry_run: Optional[bool] = Field(default=UNSET, alias="DryRun")
    """Checks whether you have the required permissions for the action, without actually making the request, and
    provides an error response. If you have the required permissions, the error response is DryRunOperation. Otherwise,
    it is UnauthorizedOperation."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """The token for the next page of results."""


class ActionDescribeNetworkInsightsAccessScopesRequestDict(TypedDict):
    action: Literal["DescribeNetworkInsightsAccessScopes"]
    version: Literal["2016-11-15"]
    network_insights_access_scope_ids: NotRequired[list[str]]
    filters: NotRequired[list[FilterDict]]
    max_results: NotRequired[int]
    dry_run: NotRequired[bool]
    next_token: NotRequired[str]
