from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .client_vpn_route import ClientVpnRoute, ClientVpnRouteDict


class DescribeClientVpnRoutesResult(SdkBaseModel):
    routes: Optional[list[ClientVpnRoute]] = Field(default=UNSET, alias="Routes")
    """Information about the Client VPN endpoint routes."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """The token to use to retrieve the next page of results. This value is null when there are no more results to
    return."""


class DescribeClientVpnRoutesResultDict(TypedDict):
    routes: NotRequired[list[ClientVpnRouteDict]]
    next_token: NotRequired[str]
