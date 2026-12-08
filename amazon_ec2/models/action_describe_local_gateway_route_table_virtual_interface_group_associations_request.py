from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .filter import Filter, FilterDict


class ActionDescribeLocalGatewayRouteTableVirtualInterfaceGroupAssociationsRequest(SdkBaseModel):
    action: Literal["DescribeLocalGatewayRouteTableVirtualInterfaceGroupAssociations"] = Field(
        default="DescribeLocalGatewayRouteTableVirtualInterfaceGroupAssociations", alias="Action"
    )
    version: Literal["2016-11-15"] = Field(default="2016-11-15", alias="Version")
    local_gateway_route_table_virtual_interface_group_association_ids: Optional[list[str]] = Field(
        default=UNSET, alias="LocalGatewayRouteTableVirtualInterfaceGroupAssociationIds"
    )
    """The IDs of the associations."""

    filters: Optional[list[Filter]] = Field(default=UNSET, alias="Filters")
    """One or more filters. local-gateway-id - The ID of a local gateway. local-gateway-route-table-arn - The Amazon
    Resource Name (ARN) of the local gateway route table for the virtual interface group. local-gateway-route-table-id -
    The ID of the local gateway route table. local-gateway-route-table-virtual-interface-group-association-id - The ID
    of the association. local-gateway-route-table-virtual-interface-group-id - The ID of the virtual interface group.
    owner-id - The ID of the Amazon Web Services account that owns the local gateway virtual interface group
    association. state - The state of the a"""

    max_results: Optional[int] = Field(default=UNSET, alias="MaxResults")
    """The maximum number of results to return with a single call. To retrieve the remaining results, make another call
    with the returned nextToken value."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """The token for the next page of results."""

    dry_run: Optional[bool] = Field(default=UNSET, alias="DryRun")
    """Checks whether you have the required permissions for the action, without actually making the request, and
    provides an error response. If you have the required permissions, the error response is DryRunOperation. Otherwise,
    it is UnauthorizedOperation."""


class ActionDescribeLocalGatewayRouteTableVirtualInterfaceGroupAssociationsRequestDict(TypedDict):
    action: Literal["DescribeLocalGatewayRouteTableVirtualInterfaceGroupAssociations"]
    version: Literal["2016-11-15"]
    local_gateway_route_table_virtual_interface_group_association_ids: NotRequired[list[str]]
    filters: NotRequired[list[FilterDict]]
    max_results: NotRequired[int]
    next_token: NotRequired[str]
    dry_run: NotRequired[bool]
