from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .filter import Filter, FilterDict


class ActionDescribeClientVpnConnectionsRequest(SdkBaseModel):
    action: Literal["DescribeClientVpnConnections"] = Field(default="DescribeClientVpnConnections", alias="Action")
    version: Literal["2016-11-15"] = Field(default="2016-11-15", alias="Version")
    client_vpn_endpoint_id: str = Field(alias="ClientVpnEndpointId")
    """The ID of the Client VPN endpoint."""

    filters: Optional[list[Filter]] = Field(default=UNSET, alias="Filters")
    """One or more filters. Filter names and values are case-sensitive. connection-id - The ID of the connection.
    username - For Active Directory client authentication, the user name of the client who established the client
    connection."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """The token to retrieve the next page of results."""

    max_results: Optional[int] = Field(default=UNSET, alias="MaxResults")
    """The maximum number of results to return for the request in a single page. The remaining results can be seen by
    sending another request with the nextToken value."""

    dry_run: Optional[bool] = Field(default=UNSET, alias="DryRun")
    """Checks whether you have the required permissions for the action, without actually making the request, and
    provides an error response. If you have the required permissions, the error response is DryRunOperation. Otherwise,
    it is UnauthorizedOperation."""


class ActionDescribeClientVpnConnectionsRequestDict(TypedDict):
    action: Literal["DescribeClientVpnConnections"]
    version: Literal["2016-11-15"]
    client_vpn_endpoint_id: str
    filters: NotRequired[list[FilterDict]]
    next_token: NotRequired[str]
    max_results: NotRequired[int]
    dry_run: NotRequired[bool]
