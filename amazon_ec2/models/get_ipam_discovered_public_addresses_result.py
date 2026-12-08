from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .ipam_discovered_public_address import IpamDiscoveredPublicAddress, IpamDiscoveredPublicAddressDict


class GetIpamDiscoveredPublicAddressesResult(SdkBaseModel):
    ipam_discovered_public_addresses: Optional[list[IpamDiscoveredPublicAddress]] = Field(
        default=UNSET, alias="IpamDiscoveredPublicAddresses"
    )
    """IPAM discovered public addresses."""

    oldest_sample_time: Optional[RFC3339DateTime] = Field(default=UNSET, alias="OldestSampleTime")
    """The oldest successful resource discovery time."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """The token to use to retrieve the next page of results. This value is null when there are no more results to
    return."""


class GetIpamDiscoveredPublicAddressesResultDict(TypedDict):
    ipam_discovered_public_addresses: NotRequired[list[IpamDiscoveredPublicAddressDict]]
    oldest_sample_time: NotRequired[RFC3339DateTime]
    next_token: NotRequired[str]
