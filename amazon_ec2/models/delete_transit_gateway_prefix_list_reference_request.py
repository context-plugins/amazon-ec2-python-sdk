from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class DeleteTransitGatewayPrefixListReferenceRequest(SdkBaseModel):
    transit_gateway_route_table_id: str = Field(alias="TransitGatewayRouteTableId")
    """The ID of the route table."""

    prefix_list_id: str = Field(alias="PrefixListId")
    """The ID of the prefix list."""

    dry_run: Optional[bool] = Field(default=UNSET, alias="DryRun")
    """Checks whether you have the required permissions for the action, without actually making the request, and
    provides an error response. If you have the required permissions, the error response is DryRunOperation. Otherwise,
    it is UnauthorizedOperation."""


class DeleteTransitGatewayPrefixListReferenceRequestDict(TypedDict):
    transit_gateway_route_table_id: str
    prefix_list_id: str
    dry_run: NotRequired[bool]
