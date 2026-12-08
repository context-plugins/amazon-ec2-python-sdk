from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .ipv6_pool import Ipv6Pool, Ipv6PoolDict


class DescribeIpv6PoolsResult(SdkBaseModel):
    ipv6_pools: Optional[list[Ipv6Pool]] = Field(default=UNSET, alias="Ipv6Pools")
    """Information about the IPv6 address pools."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """The token to use to retrieve the next page of results. This value is null when there are no more results to
    return."""


class DescribeIpv6PoolsResultDict(TypedDict):
    ipv6_pools: NotRequired[list[Ipv6PoolDict]]
    next_token: NotRequired[str]
