from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .ipam_pool_allocation import IpamPoolAllocation, IpamPoolAllocationDict


class DescribeIpamPoolAllocationsResult(SdkBaseModel):
    ipam_pool_allocations: Optional[list[IpamPoolAllocation]] = Field(default=UNSET, alias="IpamPoolAllocations")
    """Information about the IPAM pool allocations."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """The token to use to retrieve the next page of results. This value is null when there are no more results to
    return."""


class DescribeIpamPoolAllocationsResultDict(TypedDict):
    ipam_pool_allocations: NotRequired[list[IpamPoolAllocationDict]]
    next_token: NotRequired[str]
