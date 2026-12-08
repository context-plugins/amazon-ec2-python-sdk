from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .filter import Filter, FilterDict


class ActionDescribeLocalGatewayVirtualInterfacesRequest(SdkBaseModel):
    action: Literal["DescribeLocalGatewayVirtualInterfaces"] = Field(
        default="DescribeLocalGatewayVirtualInterfaces", alias="Action"
    )
    version: Literal["2016-11-15"] = Field(default="2016-11-15", alias="Version")
    local_gateway_virtual_interface_ids: Optional[list[str]] = Field(
        default=UNSET, alias="LocalGatewayVirtualInterfaceIds"
    )
    """The IDs of the virtual interfaces."""

    filters: Optional[list[Filter]] = Field(default=UNSET, alias="Filters")
    """One or more filters. local-address - The local address. local-bgp-asn - The Border Gateway Protocol (BGP)
    Autonomous System Number (ASN) of the local gateway. local-gateway-id - The ID of the local gateway.
    local-gateway-virtual-interface-id - The ID of the virtual interface. owner-id - The ID of the Amazon Web Services
    account that owns the local gateway virtual interface. peer-address - The peer address. peer-bgp-asn - The peer BGP
    ASN. vlan - The ID of the VLAN."""

    max_results: Optional[int] = Field(default=UNSET, alias="MaxResults")
    """The maximum number of results to return with a single call. To retrieve the remaining results, make another call
    with the returned nextToken value."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """The token for the next page of results."""

    dry_run: Optional[bool] = Field(default=UNSET, alias="DryRun")
    """Checks whether you have the required permissions for the action, without actually making the request, and
    provides an error response. If you have the required permissions, the error response is DryRunOperation. Otherwise,
    it is UnauthorizedOperation."""


class ActionDescribeLocalGatewayVirtualInterfacesRequestDict(TypedDict):
    action: Literal["DescribeLocalGatewayVirtualInterfaces"]
    version: Literal["2016-11-15"]
    local_gateway_virtual_interface_ids: NotRequired[list[str]]
    filters: NotRequired[list[FilterDict]]
    max_results: NotRequired[int]
    next_token: NotRequired[str]
    dry_run: NotRequired[bool]
