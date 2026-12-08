from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .ipam_pool_cidr import IpamPoolCidr, IpamPoolCidrDict


class DeprovisionIpamPoolCidrResult(SdkBaseModel):
    ipam_pool_cidr: Optional[IpamPoolCidr] = Field(default=UNSET, alias="IpamPoolCidr")


class DeprovisionIpamPoolCidrResultDict(TypedDict):
    ipam_pool_cidr: NotRequired[IpamPoolCidrDict]
