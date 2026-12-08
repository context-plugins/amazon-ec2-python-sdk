from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .filter import Filter, FilterDict


class ActionDescribeTransitGatewayMulticastDomainsRequest(SdkBaseModel):
    action: Literal["DescribeTransitGatewayMulticastDomains"] = Field(
        default="DescribeTransitGatewayMulticastDomains", alias="Action"
    )
    version: Literal["2016-11-15"] = Field(default="2016-11-15", alias="Version")
    transit_gateway_multicast_domain_ids: Optional[list[str]] = Field(
        default=UNSET, alias="TransitGatewayMulticastDomainIds"
    )
    """The ID of the transit gateway multicast domain."""

    filters: Optional[list[Filter]] = Field(default=UNSET, alias="Filters")
    """One or more filters. The possible values are: state - The state of the transit gateway multicast domain. Valid
    values are pending | available | deleting | deleted. transit-gateway-id - The ID of the transit gateway.
    transit-gateway-multicast-domain-id - The ID of the transit gateway multicast domain."""

    max_results: Optional[int] = Field(default=UNSET, alias="MaxResults")
    """The maximum number of results to return with a single call. To retrieve the remaining results, make another call
    with the returned nextToken value."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """The token for the next page of results."""

    dry_run: Optional[bool] = Field(default=UNSET, alias="DryRun")
    """Checks whether you have the required permissions for the action, without actually making the request, and
    provides an error response. If you have the required permissions, the error response is DryRunOperation. Otherwise,
    it is UnauthorizedOperation."""


class ActionDescribeTransitGatewayMulticastDomainsRequestDict(TypedDict):
    action: Literal["DescribeTransitGatewayMulticastDomains"]
    version: Literal["2016-11-15"]
    transit_gateway_multicast_domain_ids: NotRequired[list[str]]
    filters: NotRequired[list[FilterDict]]
    max_results: NotRequired[int]
    next_token: NotRequired[str]
    dry_run: NotRequired[bool]
