from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .filter import Filter, FilterDict


class ActionDescribeLocalGatewayVirtualInterfaceGroupsRequest(SdkBaseModel):
    action: Literal["DescribeLocalGatewayVirtualInterfaceGroups"] = Field(
        default="DescribeLocalGatewayVirtualInterfaceGroups", alias="Action"
    )
    version: Literal["2016-11-15"] = Field(default="2016-11-15", alias="Version")
    local_gateway_virtual_interface_group_ids: Optional[list[str]] = Field(
        default=UNSET, alias="LocalGatewayVirtualInterfaceGroupIds"
    )
    """The IDs of the virtual interface groups."""

    filters: Optional[list[Filter]] = Field(default=UNSET, alias="Filters")
    """One or more filters. local-gateway-id - The ID of a local gateway. local-gateway-virtual-interface-group-id - The
    ID of the virtual interface group. local-gateway-virtual-interface-id - The ID of the virtual interface. owner-id -
    The ID of the Amazon Web Services account that owns the local gateway virtual interface group."""

    max_results: Optional[int] = Field(default=UNSET, alias="MaxResults")
    """The maximum number of results to return with a single call. To retrieve the remaining results, make another call
    with the returned nextToken value."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """The token for the next page of results."""

    dry_run: Optional[bool] = Field(default=UNSET, alias="DryRun")
    """Checks whether you have the required permissions for the action, without actually making the request, and
    provides an error response. If you have the required permissions, the error response is DryRunOperation. Otherwise,
    it is UnauthorizedOperation."""


class ActionDescribeLocalGatewayVirtualInterfaceGroupsRequestDict(TypedDict):
    action: Literal["DescribeLocalGatewayVirtualInterfaceGroups"]
    version: Literal["2016-11-15"]
    local_gateway_virtual_interface_group_ids: NotRequired[list[str]]
    filters: NotRequired[list[FilterDict]]
    max_results: NotRequired[int]
    next_token: NotRequired[str]
    dry_run: NotRequired[bool]
