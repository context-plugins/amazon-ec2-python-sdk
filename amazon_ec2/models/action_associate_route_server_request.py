from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ActionAssociateRouteServerRequest(SdkBaseModel):
    action: Literal["AssociateRouteServer"] = Field(default="AssociateRouteServer", alias="Action")
    version: Literal["2016-11-15"] = Field(default="2016-11-15", alias="Version")
    route_server_id: str = Field(alias="RouteServerId")
    """The unique identifier for the route server to be associated."""

    vpc_id: str = Field(alias="VpcId")
    """The ID of the VPC to associate with the route server."""

    dry_run: Optional[bool] = Field(default=UNSET, alias="DryRun")
    """A check for whether you have the required permissions for the action without actually making the request and
    provides an error response. If you have the required permissions, the error response is DryRunOperation. Otherwise,
    it is UnauthorizedOperation."""


class ActionAssociateRouteServerRequestDict(TypedDict):
    action: Literal["AssociateRouteServer"]
    version: Literal["2016-11-15"]
    route_server_id: str
    vpc_id: str
    dry_run: NotRequired[bool]
