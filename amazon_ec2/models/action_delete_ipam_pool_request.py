from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ActionDeleteIpamPoolRequest(SdkBaseModel):
    action: Literal["DeleteIpamPool"] = Field(default="DeleteIpamPool", alias="Action")
    version: Literal["2016-11-15"] = Field(default="2016-11-15", alias="Version")
    dry_run: Optional[bool] = Field(default=UNSET, alias="DryRun")
    """A check for whether you have the required permissions for the action without actually making the request and
    provides an error response. If you have the required permissions, the error response is DryRunOperation. Otherwise,
    it is UnauthorizedOperation."""

    ipam_pool_id: str = Field(alias="IpamPoolId")
    """The ID of the pool to delete."""

    cascade: Optional[bool] = Field(default=UNSET, alias="Cascade")
    """Enables you to quickly delete an IPAM pool and all resources within that pool, including provisioned CIDRs,
    allocations, and other pools. You can only use this option to delete pools in the private scope or pools in the
    public scope with a source resource. A source resource is a resource used to provision CIDRs to a resource planning
    pool."""


class ActionDeleteIpamPoolRequestDict(TypedDict):
    action: Literal["DeleteIpamPool"]
    version: Literal["2016-11-15"]
    dry_run: NotRequired[bool]
    ipam_pool_id: str
    cascade: NotRequired[bool]
