from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ActionCreateClientVpnRouteRequest(SdkBaseModel):
    action: Literal["CreateClientVpnRoute"] = Field(default="CreateClientVpnRoute", alias="Action")
    version: Literal["2016-11-15"] = Field(default="2016-11-15", alias="Version")
    client_vpn_endpoint_id: str = Field(alias="ClientVpnEndpointId")
    """The ID of the Client VPN endpoint to which to add the route."""

    destination_cidr_block: str = Field(alias="DestinationCidrBlock")
    """The IPv4 address range, in CIDR notation, of the route destination. For example: To add a route for Internet
    access, enter 0.0.0.0/0 To add a route for a peered VPC, enter the peered VPC's IPv4 CIDR range To add a route for
    an on-premises network, enter the Amazon Web Services Site-to-Site VPN connection's IPv4 CIDR range To add a route
    for the local network, enter the client CIDR range"""

    target_vpc_subnet_id: Optional[str] = Field(default=UNSET, alias="TargetVpcSubnetId")
    """The ID of the subnet through which you want to route traffic. The specified subnet must be an existing target
    network of the Client VPN endpoint. Alternatively, if you're adding a route for the local network, specify local.
    This parameter is required for VPC-based Client VPN endpoints. For Transit Gateway-based endpoints, this parameter
    is not required."""

    description: Optional[str] = Field(default=UNSET, alias="Description")
    """A brief description of the route."""

    client_token: Optional[str] = Field(default=UNSET, alias="ClientToken")
    """Unique, case-sensitive identifier that you provide to ensure the idempotency of the request. For more
    information, see Ensuring idempotency."""

    dry_run: Optional[bool] = Field(default=UNSET, alias="DryRun")
    """Checks whether you have the required permissions for the action, without actually making the request, and
    provides an error response. If you have the required permissions, the error response is DryRunOperation. Otherwise,
    it is UnauthorizedOperation."""


class ActionCreateClientVpnRouteRequestDict(TypedDict):
    action: Literal["CreateClientVpnRoute"]
    version: Literal["2016-11-15"]
    client_vpn_endpoint_id: str
    destination_cidr_block: str
    target_vpc_subnet_id: NotRequired[str]
    description: NotRequired[str]
    client_token: NotRequired[str]
    dry_run: NotRequired[bool]
