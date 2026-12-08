from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class DeprovisionIpamPoolCidrRequest(SdkBaseModel):
    dry_run: Optional[bool] = Field(default=UNSET, alias="DryRun")
    """A check for whether you have the required permissions for the action without actually making the request and
    provides an error response. If you have the required permissions, the error response is DryRunOperation. Otherwise,
    it is UnauthorizedOperation."""

    ipam_pool_id: str = Field(alias="IpamPoolId")
    """The ID of the pool that has the CIDR you want to deprovision."""

    cidr: Optional[str] = Field(default=UNSET, alias="Cidr")
    """The CIDR which you want to deprovision from the pool."""


class DeprovisionIpamPoolCidrRequestDict(TypedDict):
    dry_run: NotRequired[bool]
    ipam_pool_id: str
    cidr: NotRequired[str]
