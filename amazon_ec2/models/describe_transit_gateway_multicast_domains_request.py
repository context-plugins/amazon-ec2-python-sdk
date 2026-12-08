from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .filter import Filter, FilterDict


class DescribeTransitGatewayMulticastDomainsRequest(SdkBaseModel):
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


class DescribeTransitGatewayMulticastDomainsRequestDict(TypedDict):
    transit_gateway_multicast_domain_ids: NotRequired[list[str]]
    filters: NotRequired[list[FilterDict]]
    max_results: NotRequired[int]
    next_token: NotRequired[str]
    dry_run: NotRequired[bool]
