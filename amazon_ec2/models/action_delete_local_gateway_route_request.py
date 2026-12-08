from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ActionDeleteLocalGatewayRouteRequest(SdkBaseModel):
    action: Literal["DeleteLocalGatewayRoute"] = Field(default="DeleteLocalGatewayRoute", alias="Action")
    version: Literal["2016-11-15"] = Field(default="2016-11-15", alias="Version")
    destination_cidr_block: Optional[str] = Field(default=UNSET, alias="DestinationCidrBlock")
    """The CIDR range for the route. This must match the CIDR for the route exactly."""

    local_gateway_route_table_id: str = Field(alias="LocalGatewayRouteTableId")
    """The ID of the local gateway route table."""

    dry_run: Optional[bool] = Field(default=UNSET, alias="DryRun")
    """Checks whether you have the required permissions for the action, without actually making the request, and
    provides an error response. If you have the required permissions, the error response is DryRunOperation. Otherwise,
    it is UnauthorizedOperation."""

    destination_prefix_list_id: Optional[str] = Field(default=UNSET, alias="DestinationPrefixListId")
    """Use a prefix list in place of DestinationCidrBlock. You cannot use DestinationPrefixListId and
    DestinationCidrBlock in the same request."""


class ActionDeleteLocalGatewayRouteRequestDict(TypedDict):
    action: Literal["DeleteLocalGatewayRoute"]
    version: Literal["2016-11-15"]
    destination_cidr_block: NotRequired[str]
    local_gateway_route_table_id: str
    dry_run: NotRequired[bool]
    destination_prefix_list_id: NotRequired[str]
