from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ActionDeleteLocalGatewayRouteTableRequest(SdkBaseModel):
    action: Literal["DeleteLocalGatewayRouteTable"] = Field(default="DeleteLocalGatewayRouteTable", alias="Action")
    version: Literal["2016-11-15"] = Field(default="2016-11-15", alias="Version")
    local_gateway_route_table_id: str = Field(alias="LocalGatewayRouteTableId")
    """The ID of the local gateway route table."""

    dry_run: Optional[bool] = Field(default=UNSET, alias="DryRun")
    """Checks whether you have the required permissions for the action, without actually making the request, and
    provides an error response. If you have the required permissions, the error response is DryRunOperation. Otherwise,
    it is UnauthorizedOperation."""


class ActionDeleteLocalGatewayRouteTableRequestDict(TypedDict):
    action: Literal["DeleteLocalGatewayRouteTable"]
    version: Literal["2016-11-15"]
    local_gateway_route_table_id: str
    dry_run: NotRequired[bool]
