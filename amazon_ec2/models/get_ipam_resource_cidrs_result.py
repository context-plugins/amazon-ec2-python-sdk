from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .ipam_resource_cidr import IpamResourceCidr, IpamResourceCidrDict


class GetIpamResourceCidrsResult(SdkBaseModel):
    next_token: Optional[str] = Field(default=UNSET, alias="NextToken")
    """The token to use to retrieve the next page of results. This value is null when there are no more results to
    return."""

    ipam_resource_cidrs: Optional[list[IpamResourceCidr]] = Field(default=UNSET, alias="IpamResourceCidrs")
    """The resource CIDRs."""


class GetIpamResourceCidrsResultDict(TypedDict):
    next_token: NotRequired[str]
    ipam_resource_cidrs: NotRequired[list[IpamResourceCidrDict]]
