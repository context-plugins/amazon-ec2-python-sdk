from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ReleaseIpamPoolAllocationRequest(SdkBaseModel):
    dry_run: Optional[bool] = Field(default=UNSET, alias="DryRun")
    """A check for whether you have the required permissions for the action without actually making the request and
    provides an error response. If you have the required permissions, the error response is DryRunOperation. Otherwise,
    it is UnauthorizedOperation."""

    ipam_pool_id: str = Field(alias="IpamPoolId")
    """The ID of the IPAM pool which contains the allocation you want to release."""

    cidr: str = Field(alias="Cidr")
    """The CIDR of the allocation you want to release."""

    ipam_pool_allocation_id: str = Field(alias="IpamPoolAllocationId")
    """The ID of the allocation."""


class ReleaseIpamPoolAllocationRequestDict(TypedDict):
    dry_run: NotRequired[bool]
    ipam_pool_id: str
    cidr: str
    ipam_pool_allocation_id: str
