from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class DisableRouteServerPropagationRequest(SdkBaseModel):
    route_server_id: str = Field(alias="RouteServerId")
    """The ID of the route server for which to disable propagation."""

    route_table_id: str = Field(alias="RouteTableId")
    """The ID of the route table for which to disable route server propagation."""

    dry_run: Optional[bool] = Field(default=UNSET, alias="DryRun")
    """A check for whether you have the required permissions for the action without actually making the request and
    provides an error response. If you have the required permissions, the error response is DryRunOperation. Otherwise,
    it is UnauthorizedOperation."""


class DisableRouteServerPropagationRequestDict(TypedDict):
    route_server_id: str
    route_table_id: str
    dry_run: NotRequired[bool]
