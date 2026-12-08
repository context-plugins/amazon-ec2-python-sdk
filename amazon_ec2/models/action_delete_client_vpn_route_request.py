from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ActionDeleteClientVpnRouteRequest(SdkBaseModel):
    action: Literal["DeleteClientVpnRoute"] = Field(default="DeleteClientVpnRoute", alias="Action")
    version: Literal["2016-11-15"] = Field(default="2016-11-15", alias="Version")
    client_vpn_endpoint_id: str = Field(alias="ClientVpnEndpointId")
    """The ID of the Client VPN endpoint from which the route is to be deleted."""

    target_vpc_subnet_id: Optional[str] = Field(default=UNSET, alias="TargetVpcSubnetId")
    """The ID of the target subnet used by the route."""

    destination_cidr_block: str = Field(alias="DestinationCidrBlock")
    """The IPv4 address range, in CIDR notation, of the route to be deleted."""

    dry_run: Optional[bool] = Field(default=UNSET, alias="DryRun")
    """Checks whether you have the required permissions for the action, without actually making the request, and
    provides an error response. If you have the required permissions, the error response is DryRunOperation. Otherwise,
    it is UnauthorizedOperation."""


class ActionDeleteClientVpnRouteRequestDict(TypedDict):
    action: Literal["DeleteClientVpnRoute"]
    version: Literal["2016-11-15"]
    client_vpn_endpoint_id: str
    target_vpc_subnet_id: NotRequired[str]
    destination_cidr_block: str
    dry_run: NotRequired[bool]
