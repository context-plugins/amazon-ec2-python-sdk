from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .ipam_pool import IpamPool, IpamPoolDict


class ModifyIpamPoolResult(SdkBaseModel):
    ipam_pool: Optional[IpamPool] = Field(default=UNSET, alias="IpamPool")


class ModifyIpamPoolResultDict(TypedDict):
    ipam_pool: NotRequired[IpamPoolDict]
