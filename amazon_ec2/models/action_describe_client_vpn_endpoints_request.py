from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .filter import Filter, FilterDict


class ActionDescribeClientVpnEndpointsRequest(SdkBaseModel):
    action: Literal["DescribeClientVpnEndpoints"] = Field(default="DescribeClientVpnEndpoints", alias="Action")
    version: Literal["2016-11-15"] = Field(default="2016-11-15", alias="Version")
    client_vpn_endpoint_ids: Optional[list[str]] = Field(default=UNSET, alias="ClientVpnEndpointIds")
    """The ID of the Client VPN endpoint."""

    max_results: Optional[int] = Field(default=UNSET, alias="MaxResults")
    """The maximum number of results to return for the request in a single page. The remaining results can be seen by
    sending another request with the nextToken value."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """The token to retrieve the next page of results."""

    filters: Optional[list[Filter]] = Field(default=UNSET, alias="Filters")
    """One or more filters. Filter names and values are case-sensitive. endpoint-id - The ID of the Client VPN endpoint.
    transport-protocol - The transport protocol (tcp | udp)."""

    dry_run: Optional[bool] = Field(default=UNSET, alias="DryRun")
    """Checks whether you have the required permissions for the action, without actually making the request, and
    provides an error response. If you have the required permissions, the error response is DryRunOperation. Otherwise,
    it is UnauthorizedOperation."""


class ActionDescribeClientVpnEndpointsRequestDict(TypedDict):
    action: Literal["DescribeClientVpnEndpoints"]
    version: Literal["2016-11-15"]
    client_vpn_endpoint_ids: NotRequired[list[str]]
    max_results: NotRequired[int]
    next_token: NotRequired[str]
    filters: NotRequired[list[FilterDict]]
    dry_run: NotRequired[bool]
