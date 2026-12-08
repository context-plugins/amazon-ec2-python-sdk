from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class ActionModifyIpamPoolAllocationRequest(SdkBaseModel):
    action: Literal["ModifyIpamPoolAllocation"] = Field(default="ModifyIpamPoolAllocation", alias="Action")
    version: Literal["2016-11-15"] = Field(default="2016-11-15", alias="Version")
    dry_run: Optional[bool] = Field(default=UNSET, alias="DryRun")
    """A check for whether you have the required permissions for the action without actually making the request and
    provides an error response. If you have the required permissions, the error response is DryRunOperation. Otherwise,
    it is UnauthorizedOperation."""

    ipam_pool_allocation_id: str = Field(alias="IpamPoolAllocationId")
    """The ID of the IPAM pool allocation you want to modify."""

    description: Optional[str] = Field(default=UNSET, alias="Description")
    """The new description for the IPAM pool allocation. If you submit a null value, the description is removed from the
    allocation."""


class ActionModifyIpamPoolAllocationRequestDict(TypedDict):
    action: Literal["ModifyIpamPoolAllocation"]
    version: Literal["2016-11-15"]
    dry_run: NotRequired[bool]
    ipam_pool_allocation_id: str
    description: NotRequired[str]
