from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .ipam_resource_cidr import IpamResourceCidr, IpamResourceCidrDict


class ModifyIpamResourceCidrResult(SdkBaseModel):
    ipam_resource_cidr: Optional[IpamResourceCidr] = Field(default=UNSET, alias="IpamResourceCidr")


class ModifyIpamResourceCidrResultDict(TypedDict):
    ipam_resource_cidr: NotRequired[IpamResourceCidrDict]
