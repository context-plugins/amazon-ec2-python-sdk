from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .ipam_pool_cidr import IpamPoolCidr, IpamPoolCidrDict


class GetIpamPoolCidrsResult(SdkBaseModel):
    ipam_pool_cidrs: Optional[list[IpamPoolCidr]] = Field(default=UNSET, alias="IpamPoolCidrs")
    """Information about the CIDRs provisioned to an IPAM pool."""

    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """The token to use to retrieve the next page of results. This value is null when there are no more results to
    return."""


class GetIpamPoolCidrsResultDict(TypedDict):
    ipam_pool_cidrs: NotRequired[list[IpamPoolCidrDict]]
    next_token: NotRequired[str]
