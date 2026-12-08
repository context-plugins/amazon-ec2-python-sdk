from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class DeprovisionPublicIpv4PoolCidrResult(SdkBaseModel):
    pool_id: Optional[str] = Field(default=UNSET, alias="PoolId")
    """The ID of the pool that you deprovisioned the CIDR from."""

    deprovisioned_addresses: Optional[list[str]] = Field(default=UNSET, alias="DeprovisionedAddresses")
    """The deprovisioned CIDRs."""


class DeprovisionPublicIpv4PoolCidrResultDict(TypedDict):
    pool_id: NotRequired[str]
    deprovisioned_addresses: NotRequired[list[str]]
