from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class DeleteRouteServerRequest(SdkBaseModel):
    route_server_id: str = Field(alias="RouteServerId")
    """The ID of the route server to delete."""

    dry_run: Optional[bool] = Field(default=UNSET, alias="DryRun")
    """A check for whether you have the required permissions for the action without actually making the request and
    provides an error response. If you have the required permissions, the error response is DryRunOperation. Otherwise,
    it is UnauthorizedOperation."""


class DeleteRouteServerRequestDict(TypedDict):
    route_server_id: str
    dry_run: NotRequired[bool]
