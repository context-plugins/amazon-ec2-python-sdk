from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .filter import Filter, FilterDict


class ActionGetRouteServerRoutingDatabaseRequest(SdkBaseModel):
    action: Literal["GetRouteServerRoutingDatabase"] = Field(default="GetRouteServerRoutingDatabase", alias="Action")
    version: Literal["2016-11-15"] = Field(default="2016-11-15", alias="Version")
    route_server_id: str = Field(alias="RouteServerId")
    """The ID of the route server for which to get the routing database."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """The token for the next page of results."""

    max_results: Optional[int] = Field(default=UNSET, alias="MaxResults")
    """The maximum number of routing database entries to return in a single response."""

    dry_run: Optional[bool] = Field(default=UNSET, alias="DryRun")
    """A check for whether you have the required permissions for the action without actually making the request and
    provides an error response. If you have the required permissions, the error response is DryRunOperation. Otherwise,
    it is UnauthorizedOperation."""

    filters: Optional[list[Filter]] = Field(default=UNSET, alias="Filters")
    """Filters to apply to the routing database query."""


class ActionGetRouteServerRoutingDatabaseRequestDict(TypedDict):
    action: Literal["GetRouteServerRoutingDatabase"]
    version: Literal["2016-11-15"]
    route_server_id: str
    next_token: NotRequired[str]
    max_results: NotRequired[int]
    dry_run: NotRequired[bool]
    filters: NotRequired[list[FilterDict]]
