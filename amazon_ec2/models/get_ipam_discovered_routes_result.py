from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .ipam_discovered_route import IpamDiscoveredRoute, IpamDiscoveredRouteDict


class GetIpamDiscoveredRoutesResult(SdkBaseModel):
    ipam_discovered_routes: Optional[list[IpamDiscoveredRoute]] = Field(default=UNSET, alias="IpamDiscoveredRoutes")
    """The discovered BGP routes."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """The token to use to retrieve the next page of results."""


class GetIpamDiscoveredRoutesResultDict(TypedDict):
    ipam_discovered_routes: NotRequired[list[IpamDiscoveredRouteDict]]
    next_token: NotRequired[str]
