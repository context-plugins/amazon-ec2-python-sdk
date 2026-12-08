from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ActionDeleteRouteServerEndpointRequest(SdkBaseModel):
    action: Literal["DeleteRouteServerEndpoint"] = Field(default="DeleteRouteServerEndpoint", alias="Action")
    version: Literal["2016-11-15"] = Field(default="2016-11-15", alias="Version")
    route_server_endpoint_id: str = Field(alias="RouteServerEndpointId")
    """The ID of the route server endpoint to delete."""

    dry_run: Optional[bool] = Field(default=UNSET, alias="DryRun")
    """A check for whether you have the required permissions for the action without actually making the request and
    provides an error response. If you have the required permissions, the error response is DryRunOperation. Otherwise,
    it is UnauthorizedOperation."""


class ActionDeleteRouteServerEndpointRequestDict(TypedDict):
    action: Literal["DeleteRouteServerEndpoint"]
    version: Literal["2016-11-15"]
    route_server_endpoint_id: str
    dry_run: NotRequired[bool]
