from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .access_scope_path_request import AccessScopePathRequest, AccessScopePathRequestDict
from .tag_specification import TagSpecification, TagSpecificationDict


class ActionCreateNetworkInsightsAccessScopeRequest(SdkBaseModel):
    action: Literal["CreateNetworkInsightsAccessScope"] = Field(
        default="CreateNetworkInsightsAccessScope", alias="Action"
    )
    version: Literal["2016-11-15"] = Field(default="2016-11-15", alias="Version")
    match_paths: Optional[list[AccessScopePathRequest]] = Field(default=UNSET, alias="MatchPaths")
    """The paths to match."""

    exclude_paths: Optional[list[AccessScopePathRequest]] = Field(default=UNSET, alias="ExcludePaths")
    """The paths to exclude."""

    client_token: str = Field(alias="ClientToken")
    """Unique, case-sensitive identifier that you provide to ensure the idempotency of the request. For more
    information, see How to ensure idempotency."""

    tag_specifications: Optional[list[TagSpecification]] = Field(default=UNSET, alias="TagSpecifications")
    """The tags to apply."""

    dry_run: Optional[bool] = Field(default=UNSET, alias="DryRun")
    """Checks whether you have the required permissions for the action, without actually making the request, and
    provides an error response. If you have the required permissions, the error response is DryRunOperation. Otherwise,
    it is UnauthorizedOperation."""


class ActionCreateNetworkInsightsAccessScopeRequestDict(TypedDict):
    action: Literal["CreateNetworkInsightsAccessScope"]
    version: Literal["2016-11-15"]
    match_paths: NotRequired[list[AccessScopePathRequestDict]]
    exclude_paths: NotRequired[list[AccessScopePathRequestDict]]
    client_token: str
    tag_specifications: NotRequired[list[TagSpecificationDict]]
    dry_run: NotRequired[bool]
