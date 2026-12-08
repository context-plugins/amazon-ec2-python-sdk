from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .transit_gateway_multicast_domain import TransitGatewayMulticastDomain, TransitGatewayMulticastDomainDict


class DescribeTransitGatewayMulticastDomainsResult(SdkBaseModel):
    transit_gateway_multicast_domains: Optional[list[TransitGatewayMulticastDomain]] = Field(
        default=UNSET, alias="TransitGatewayMulticastDomains"
    )
    """Information about the transit gateway multicast domains."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """The token to use to retrieve the next page of results. This value is null when there are no more results to
    return."""


class DescribeTransitGatewayMulticastDomainsResultDict(TypedDict):
    transit_gateway_multicast_domains: NotRequired[list[TransitGatewayMulticastDomainDict]]
    next_token: NotRequired[str]
