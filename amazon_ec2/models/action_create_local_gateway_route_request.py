from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ActionCreateLocalGatewayRouteRequest(SdkBaseModel):
    action: Literal["CreateLocalGatewayRoute"] = Field(default="CreateLocalGatewayRoute", alias="Action")
    version: Literal["2016-11-15"] = Field(default="2016-11-15", alias="Version")
    destination_cidr_block: Optional[str] = Field(default=UNSET, alias="DestinationCidrBlock")
    """The CIDR range used for destination matches. Routing decisions are based on the most specific match."""

    local_gateway_route_table_id: str = Field(alias="LocalGatewayRouteTableId")
    """The ID of the local gateway route table."""

    local_gateway_virtual_interface_group_id: Optional[str] = Field(
        default=UNSET, alias="LocalGatewayVirtualInterfaceGroupId"
    )
    """The ID of the virtual interface group."""

    dry_run: Optional[bool] = Field(default=UNSET, alias="DryRun")
    """Checks whether you have the required permissions for the action, without actually making the request, and
    provides an error response. If you have the required permissions, the error response is DryRunOperation. Otherwise,
    it is UnauthorizedOperation."""

    network_interface_id: Optional[str] = Field(default=UNSET, alias="NetworkInterfaceId")
    """The ID of the network interface."""

    destination_prefix_list_id: Optional[str] = Field(default=UNSET, alias="DestinationPrefixListId")
    """The ID of the prefix list. Use a prefix list in place of DestinationCidrBlock. You cannot use
    DestinationPrefixListId and DestinationCidrBlock in the same request."""


class ActionCreateLocalGatewayRouteRequestDict(TypedDict):
    action: Literal["CreateLocalGatewayRoute"]
    version: Literal["2016-11-15"]
    destination_cidr_block: NotRequired[str]
    local_gateway_route_table_id: str
    local_gateway_virtual_interface_group_id: NotRequired[str]
    dry_run: NotRequired[bool]
    network_interface_id: NotRequired[str]
    destination_prefix_list_id: NotRequired[str]
