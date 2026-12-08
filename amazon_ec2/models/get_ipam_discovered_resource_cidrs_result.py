from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .ipam_discovered_resource_cidr import IpamDiscoveredResourceCidr, IpamDiscoveredResourceCidrDict


class GetIpamDiscoveredResourceCidrsResult(SdkBaseModel):
    ipam_discovered_resource_cidrs: Optional[list[IpamDiscoveredResourceCidr]] = Field(
        default=UNSET, alias="IpamDiscoveredResourceCidrs"
    )
    """Discovered resource CIDRs."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """Specify the pagination token from a previous request to retrieve the next page of results."""


class GetIpamDiscoveredResourceCidrsResultDict(TypedDict):
    ipam_discovered_resource_cidrs: NotRequired[list[IpamDiscoveredResourceCidrDict]]
    next_token: NotRequired[str]
