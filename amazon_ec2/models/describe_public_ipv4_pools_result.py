from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .public_ipv4_pool import PublicIpv4Pool, PublicIpv4PoolDict


class DescribePublicIpv4PoolsResult(SdkBaseModel):
    public_ipv4_pools: Optional[list[PublicIpv4Pool]] = Field(default=UNSET, alias="PublicIpv4Pools")
    """Information about the address pools."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """The token to use to retrieve the next page of results. This value is null when there are no more results to
    return."""


class DescribePublicIpv4PoolsResultDict(TypedDict):
    public_ipv4_pools: NotRequired[list[PublicIpv4PoolDict]]
    next_token: NotRequired[str]
