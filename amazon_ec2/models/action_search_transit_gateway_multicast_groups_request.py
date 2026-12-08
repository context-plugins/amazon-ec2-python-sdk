from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .filter import Filter, FilterDict


class ActionSearchTransitGatewayMulticastGroupsRequest(SdkBaseModel):
    action: Literal["SearchTransitGatewayMulticastGroups"] = Field(
        default="SearchTransitGatewayMulticastGroups", alias="Action"
    )
    version: Literal["2016-11-15"] = Field(default="2016-11-15", alias="Version")
    transit_gateway_multicast_domain_id: str = Field(alias="TransitGatewayMulticastDomainId")
    """The ID of the transit gateway multicast domain."""

    filters: Optional[list[Filter]] = Field(default=UNSET, alias="Filters")
    """One or more filters. The possible values are: group-ip-address - The IP address of the transit gateway multicast
    group. is-group-member - The resource is a group member. Valid values are true | false. is-group-source - The
    resource is a group source. Valid values are true | false. member-type - The member type. Valid values are igmp |
    static. resource-id - The ID of the resource. resource-type - The type of resource. Valid values are vpc | vpn |
    direct-connect-gateway | tgw-peering. source-type - The source type. Valid values are igmp | static. subnet-id - The
    ID of the subnet. transit-gateway"""

    max_results: Optional[int] = Field(default=UNSET, alias="MaxResults")
    """The maximum number of results to return with a single call. To retrieve the remaining results, make another call
    with the returned nextToken value."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """The token for the next page of results."""

    dry_run: Optional[bool] = Field(default=UNSET, alias="DryRun")
    """Checks whether you have the required permissions for the action, without actually making the request, and
    provides an error response. If you have the required permissions, the error response is DryRunOperation. Otherwise,
    it is UnauthorizedOperation."""


class ActionSearchTransitGatewayMulticastGroupsRequestDict(TypedDict):
    action: Literal["SearchTransitGatewayMulticastGroups"]
    version: Literal["2016-11-15"]
    transit_gateway_multicast_domain_id: str
    filters: NotRequired[list[FilterDict]]
    max_results: NotRequired[int]
    next_token: NotRequired[str]
    dry_run: NotRequired[bool]
