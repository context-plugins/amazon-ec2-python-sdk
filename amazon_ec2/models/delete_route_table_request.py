from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class DeleteRouteTableRequest(SdkBaseModel):
    dry_run: Optional[bool] = Field(default=UNSET, alias="DryRun")
    """Checks whether you have the required permissions for the action, without actually making the request, and
    provides an error response. If you have the required permissions, the error response is DryRunOperation. Otherwise,
    it is UnauthorizedOperation."""

    route_table_id: str = Field(alias="RouteTableId")
    """The ID of the route table."""


class DeleteRouteTableRequestDict(TypedDict):
    dry_run: NotRequired[bool]
    route_table_id: str
