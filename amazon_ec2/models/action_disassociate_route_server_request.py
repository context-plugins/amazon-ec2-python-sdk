from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ActionDisassociateRouteServerRequest(SdkBaseModel):
    action: Literal["DisassociateRouteServer"] = Field(default="DisassociateRouteServer", alias="Action")
    version: Literal["2016-11-15"] = Field(default="2016-11-15", alias="Version")
    route_server_id: str = Field(alias="RouteServerId")
    """The ID of the route server to disassociate."""

    vpc_id: str = Field(alias="VpcId")
    """The ID of the VPC to disassociate from the route server."""

    dry_run: Optional[bool] = Field(default=UNSET, alias="DryRun")
    """A check for whether you have the required permissions for the action without actually making the request and
    provides an error response. If you have the required permissions, the error response is DryRunOperation. Otherwise,
    it is UnauthorizedOperation."""


class ActionDisassociateRouteServerRequestDict(TypedDict):
    action: Literal["DisassociateRouteServer"]
    version: Literal["2016-11-15"]
    route_server_id: str
    vpc_id: str
    dry_run: NotRequired[bool]
