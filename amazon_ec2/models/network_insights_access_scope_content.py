from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .access_scope_path import AccessScopePath, AccessScopePathDict


class NetworkInsightsAccessScopeContent(SdkBaseModel):
    network_insights_access_scope_id: Optional[str] = Field(default=UNSET, alias="NetworkInsightsAccessScopeId")
    """The ID of the Network Access Scope."""

    match_paths: Optional[list[AccessScopePath]] = Field(default=UNSET, alias="MatchPaths")
    """The paths to match."""

    exclude_paths: Optional[list[AccessScopePath]] = Field(default=UNSET, alias="ExcludePaths")
    """The paths to exclude."""


class NetworkInsightsAccessScopeContentDict(TypedDict):
    network_insights_access_scope_id: NotRequired[str]
    match_paths: NotRequired[list[AccessScopePathDict]]
    exclude_paths: NotRequired[list[AccessScopePathDict]]
