from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .ipam_pool import IpamPool, IpamPoolDict


class DescribeIpamPoolsResult(SdkBaseModel):
    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """The token to use to retrieve the next page of results. This value is null when there are no more results to
    return."""

    ipam_pools: Optional[list[IpamPool]] = Field(default=UNSET, alias="IpamPools")
    """Information about the IPAM pools."""


class DescribeIpamPoolsResultDict(TypedDict):
    next_token: NotRequired[str]
    ipam_pools: NotRequired[list[IpamPoolDict]]
