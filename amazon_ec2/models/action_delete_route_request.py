from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ActionDeleteRouteRequest(SdkBaseModel):
    action: Literal["DeleteRoute"] = Field(default="DeleteRoute", alias="Action")
    version: Literal["2016-11-15"] = Field(default="2016-11-15", alias="Version")
    destination_prefix_list_id: Optional[str] = Field(default=UNSET, alias="DestinationPrefixListId")
    """The ID of the prefix list for the route."""

    dry_run: Optional[bool] = Field(default=UNSET, alias="DryRun")
    """Checks whether you have the required permissions for the action, without actually making the request, and
    provides an error response. If you have the required permissions, the error response is DryRunOperation. Otherwise,
    it is UnauthorizedOperation."""

    route_table_id: str = Field(alias="RouteTableId")
    """The ID of the route table."""

    destination_cidr_block: Optional[str] = Field(default=UNSET, alias="DestinationCidrBlock")
    """The IPv4 CIDR range for the route. The value you specify must match the CIDR for the route exactly."""

    destination_ipv6_cidr_block: Optional[str] = Field(default=UNSET, alias="DestinationIpv6CidrBlock")
    """The IPv6 CIDR range for the route. The value you specify must match the CIDR for the route exactly."""


class ActionDeleteRouteRequestDict(TypedDict):
    action: Literal["DeleteRoute"]
    version: Literal["2016-11-15"]
    destination_prefix_list_id: NotRequired[str]
    dry_run: NotRequired[bool]
    route_table_id: str
    destination_cidr_block: NotRequired[str]
    destination_ipv6_cidr_block: NotRequired[str]
