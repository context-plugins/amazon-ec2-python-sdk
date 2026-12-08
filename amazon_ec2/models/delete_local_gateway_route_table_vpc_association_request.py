from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class DeleteLocalGatewayRouteTableVpcAssociationRequest(SdkBaseModel):
    local_gateway_route_table_vpc_association_id: str = Field(alias="LocalGatewayRouteTableVpcAssociationId")
    """The ID of the association."""

    dry_run: Optional[bool] = Field(default=UNSET, alias="DryRun")
    """Checks whether you have the required permissions for the action, without actually making the request, and
    provides an error response. If you have the required permissions, the error response is DryRunOperation. Otherwise,
    it is UnauthorizedOperation."""


class DeleteLocalGatewayRouteTableVpcAssociationRequestDict(TypedDict):
    local_gateway_route_table_vpc_association_id: str
    dry_run: NotRequired[bool]
