from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .ipam_pool_allocation import IpamPoolAllocation, IpamPoolAllocationDict


class ModifyIpamPoolAllocationResult(SdkBaseModel):
    ipam_pool_allocation: Optional[IpamPoolAllocation] = Field(default=UNSET, alias="IpamPoolAllocation")


class ModifyIpamPoolAllocationResultDict(TypedDict):
    ipam_pool_allocation: NotRequired[IpamPoolAllocationDict]
