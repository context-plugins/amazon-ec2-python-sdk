from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .ipam_resource_discovery import IpamResourceDiscovery, IpamResourceDiscoveryDict


class ModifyIpamResourceDiscoveryResult(SdkBaseModel):
    ipam_resource_discovery: Optional[IpamResourceDiscovery] = Field(default=UNSET, alias="IpamResourceDiscovery")


class ModifyIpamResourceDiscoveryResultDict(TypedDict):
    ipam_resource_discovery: NotRequired[IpamResourceDiscoveryDict]
