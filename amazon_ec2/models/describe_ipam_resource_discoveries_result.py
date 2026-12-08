from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .ipam_resource_discovery import IpamResourceDiscovery, IpamResourceDiscoveryDict


class DescribeIpamResourceDiscoveriesResult(SdkBaseModel):
    ipam_resource_discoveries: Optional[list[IpamResourceDiscovery]] = Field(
        default=UNSET, alias="IpamResourceDiscoveries"
    )
    """The resource discoveries."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """The token to use to retrieve the next page of results. This value is null when there are no more results to
    return."""


class DescribeIpamResourceDiscoveriesResultDict(TypedDict):
    ipam_resource_discoveries: NotRequired[list[IpamResourceDiscoveryDict]]
    next_token: NotRequired[str]
