from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class DeleteTransitGatewayRouteRequest(SdkBaseModel):
    transit_gateway_route_table_id: str = Field(alias="TransitGatewayRouteTableId")
    """The ID of the transit gateway route table."""

    destination_cidr_block: str = Field(alias="DestinationCidrBlock")
    """The CIDR range for the route. This must match the CIDR for the route exactly."""

    dry_run: Optional[bool] = Field(default=UNSET, alias="DryRun")
    """Checks whether you have the required permissions for the action, without actually making the request, and
    provides an error response. If you have the required permissions, the error response is DryRunOperation. Otherwise,
    it is UnauthorizedOperation."""


class DeleteTransitGatewayRouteRequestDict(TypedDict):
    transit_gateway_route_table_id: str
    destination_cidr_block: str
    dry_run: NotRequired[bool]
