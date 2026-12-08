from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class DeleteRouteServerEndpointRequest(SdkBaseModel):
    route_server_endpoint_id: str = Field(alias="RouteServerEndpointId")
    """The ID of the route server endpoint to delete."""

    dry_run: Optional[bool] = Field(default=UNSET, alias="DryRun")
    """A check for whether you have the required permissions for the action without actually making the request and
    provides an error response. If you have the required permissions, the error response is DryRunOperation. Otherwise,
    it is UnauthorizedOperation."""


class DeleteRouteServerEndpointRequestDict(TypedDict):
    route_server_endpoint_id: str
    dry_run: NotRequired[bool]
