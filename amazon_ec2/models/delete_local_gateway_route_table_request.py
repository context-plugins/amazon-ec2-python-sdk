from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class DeleteLocalGatewayRouteTableRequest(SdkBaseModel):
    local_gateway_route_table_id: str = Field(alias="LocalGatewayRouteTableId")
    """The ID of the local gateway route table."""

    dry_run: Optional[bool] = Field(default=UNSET, alias="DryRun")
    """Checks whether you have the required permissions for the action, without actually making the request, and
    provides an error response. If you have the required permissions, the error response is DryRunOperation. Otherwise,
    it is UnauthorizedOperation."""


class DeleteLocalGatewayRouteTableRequestDict(TypedDict):
    local_gateway_route_table_id: str
    dry_run: NotRequired[bool]
