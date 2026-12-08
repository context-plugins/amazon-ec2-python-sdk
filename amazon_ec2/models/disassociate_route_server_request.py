from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class DisassociateRouteServerRequest(SdkBaseModel):
    route_server_id: str = Field(alias="RouteServerId")
    """The ID of the route server to disassociate."""

    vpc_id: str = Field(alias="VpcId")
    """The ID of the VPC to disassociate from the route server."""

    dry_run: Optional[bool] = Field(default=UNSET, alias="DryRun")
    """A check for whether you have the required permissions for the action without actually making the request and
    provides an error response. If you have the required permissions, the error response is DryRunOperation. Otherwise,
    it is UnauthorizedOperation."""


class DisassociateRouteServerRequestDict(TypedDict):
    route_server_id: str
    vpc_id: str
    dry_run: NotRequired[bool]
