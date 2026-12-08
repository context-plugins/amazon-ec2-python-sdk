from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ActionDisableRouteServerPropagationRequest(SdkBaseModel):
    action: Literal["DisableRouteServerPropagation"] = Field(default="DisableRouteServerPropagation", alias="Action")
    version: Literal["2016-11-15"] = Field(default="2016-11-15", alias="Version")
    route_server_id: str = Field(alias="RouteServerId")
    """The ID of the route server for which to disable propagation."""

    route_table_id: str = Field(alias="RouteTableId")
    """The ID of the route table for which to disable route server propagation."""

    dry_run: Optional[bool] = Field(default=UNSET, alias="DryRun")
    """A check for whether you have the required permissions for the action without actually making the request and
    provides an error response. If you have the required permissions, the error response is DryRunOperation. Otherwise,
    it is UnauthorizedOperation."""


class ActionDisableRouteServerPropagationRequestDict(TypedDict):
    action: Literal["DisableRouteServerPropagation"]
    version: Literal["2016-11-15"]
    route_server_id: str
    route_table_id: str
    dry_run: NotRequired[bool]
