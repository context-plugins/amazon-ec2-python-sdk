from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .filter import Filter, FilterDict


class ActionGetTransitGatewayRouteTablePropagationsRequest(SdkBaseModel):
    action: Literal["GetTransitGatewayRouteTablePropagations"] = Field(
        default="GetTransitGatewayRouteTablePropagations", alias="Action"
    )
    version: Literal["2016-11-15"] = Field(default="2016-11-15", alias="Version")
    transit_gateway_route_table_id: str = Field(alias="TransitGatewayRouteTableId")
    """The ID of the transit gateway route table."""

    filters: Optional[list[Filter]] = Field(default=UNSET, alias="Filters")
    """One or more filters. The possible values are: resource-id - The ID of the resource. resource-type - The resource
    type. Valid values are vpc | vpn | direct-connect-gateway | peering | connect. transit-gateway-attachment-id - The
    ID of the attachment."""

    max_results: Optional[int] = Field(default=UNSET, alias="MaxResults")
    """The maximum number of results to return with a single call. To retrieve the remaining results, make another call
    with the returned nextToken value."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """The token for the next page of results."""

    dry_run: Optional[bool] = Field(default=UNSET, alias="DryRun")
    """Checks whether you have the required permissions for the action, without actually making the request, and
    provides an error response. If you have the required permissions, the error response is DryRunOperation. Otherwise,
    it is UnauthorizedOperation."""


class ActionGetTransitGatewayRouteTablePropagationsRequestDict(TypedDict):
    action: Literal["GetTransitGatewayRouteTablePropagations"]
    version: Literal["2016-11-15"]
    transit_gateway_route_table_id: str
    filters: NotRequired[list[FilterDict]]
    max_results: NotRequired[int]
    next_token: NotRequired[str]
    dry_run: NotRequired[bool]
