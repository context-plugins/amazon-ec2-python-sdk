from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .public_ipv4_pool_range import PublicIpv4PoolRange, PublicIpv4PoolRangeDict


class ProvisionPublicIpv4PoolCidrResult(SdkBaseModel):
    pool_id: Optional[str] = Field(default=UNSET, alias="PoolId")
    """The ID of the pool that you want to provision the CIDR to."""

    pool_address_range: Optional[PublicIpv4PoolRange] = Field(default=UNSET, alias="PoolAddressRange")


class ProvisionPublicIpv4PoolCidrResultDict(TypedDict):
    pool_id: NotRequired[str]
    pool_address_range: NotRequired[PublicIpv4PoolRangeDict]
