from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .filter import Filter, FilterDict


class ActionDescribeClientVpnRoutesRequest(SdkBaseModel):
    action: Literal["DescribeClientVpnRoutes"] = Field(default="DescribeClientVpnRoutes", alias="Action")
    version: Literal["2016-11-15"] = Field(default="2016-11-15", alias="Version")
    client_vpn_endpoint_id: str = Field(alias="ClientVpnEndpointId")
    """The ID of the Client VPN endpoint."""

    filters: Optional[list[Filter]] = Field(default=UNSET, alias="Filters")
    """One or more filters. Filter names and values are case-sensitive. destination-cidr - The CIDR of the route
    destination. origin - How the route was associated with the Client VPN endpoint (associate | add-route).
    target-subnet - The ID of the subnet through which traffic is routed."""

    max_results: Optional[int] = Field(default=UNSET, alias="MaxResults")
    """The maximum number of results to return for the request in a single page. The remaining results can be seen by
    sending another request with the nextToken value."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """The token to retrieve the next page of results."""

    dry_run: Optional[bool] = Field(default=UNSET, alias="DryRun")
    """Checks whether you have the required permissions for the action, without actually making the request, and
    provides an error response. If you have the required permissions, the error response is DryRunOperation. Otherwise,
    it is UnauthorizedOperation."""


class ActionDescribeClientVpnRoutesRequestDict(TypedDict):
    action: Literal["DescribeClientVpnRoutes"]
    version: Literal["2016-11-15"]
    client_vpn_endpoint_id: str
    filters: NotRequired[list[FilterDict]]
    max_results: NotRequired[int]
    next_token: NotRequired[str]
    dry_run: NotRequired[bool]
