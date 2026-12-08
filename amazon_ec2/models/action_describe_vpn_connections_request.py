from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .filter import Filter, FilterDict


class ActionDescribeVpnConnectionsRequest(SdkBaseModel):
    action: Literal["DescribeVpnConnections"] = Field(default="DescribeVpnConnections", alias="Action")
    version: Literal["2016-11-15"] = Field(default="2016-11-15", alias="Version")
    filters: Optional[list[Filter]] = Field(default=UNSET, alias="Filters")
    """One or more filters. customer-gateway-configuration - The configuration information for the customer gateway.
    customer-gateway-id - The ID of a customer gateway associated with the VPN connection. state - The state of the VPN
    connection (pending | available | deleting | deleted). option.static-routes-only - Indicates whether the connection
    has static routes only. Used for devices that do not support Border Gateway Protocol (BGP).
    route.destination-cidr-block - The destination CIDR block. This corresponds to the subnet used in a customer data
    center. bgp-asn - The BGP Autonomous System Number ("""

    vpn_connection_ids: Optional[list[str]] = Field(default=UNSET, alias="VpnConnectionIds")
    """One or more VPN connection IDs. Default: Describes your VPN connections."""

    dry_run: Optional[bool] = Field(default=UNSET, alias="DryRun")
    """Checks whether you have the required permissions for the action, without actually making the request, and
    provides an error response. If you have the required permissions, the error response is DryRunOperation. Otherwise,
    it is UnauthorizedOperation."""


class ActionDescribeVpnConnectionsRequestDict(TypedDict):
    action: Literal["DescribeVpnConnections"]
    version: Literal["2016-11-15"]
    filters: NotRequired[list[FilterDict]]
    vpn_connection_ids: NotRequired[list[str]]
    dry_run: NotRequired[bool]
