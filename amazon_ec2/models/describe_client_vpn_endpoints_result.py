from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .client_vpn_endpoint import ClientVpnEndpoint, ClientVpnEndpointDict


class DescribeClientVpnEndpointsResult(SdkBaseModel):
    client_vpn_endpoints: Optional[list[ClientVpnEndpoint]] = Field(default=UNSET, alias="ClientVpnEndpoints")
    """Information about the Client VPN endpoints."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """The token to use to retrieve the next page of results. This value is null when there are no more results to
    return."""


class DescribeClientVpnEndpointsResultDict(TypedDict):
    client_vpn_endpoints: NotRequired[list[ClientVpnEndpointDict]]
    next_token: NotRequired[str]
