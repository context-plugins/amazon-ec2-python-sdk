from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class DeprovisionPublicIpv4PoolCidrRequest(SdkBaseModel):
    dry_run: Optional[bool] = Field(default=UNSET, alias="DryRun")
    """A check for whether you have the required permissions for the action without actually making the request and
    provides an error response. If you have the required permissions, the error response is DryRunOperation. Otherwise,
    it is UnauthorizedOperation."""

    pool_id: str = Field(alias="PoolId")
    """The ID of the pool that you want to deprovision the CIDR from."""

    cidr: str = Field(alias="Cidr")
    """The CIDR you want to deprovision from the pool."""


class DeprovisionPublicIpv4PoolCidrRequestDict(TypedDict):
    dry_run: NotRequired[bool]
    pool_id: str
    cidr: str
