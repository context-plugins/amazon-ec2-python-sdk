from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .ipam_resource_discovery import IpamResourceDiscovery, IpamResourceDiscoveryDict


class CreateIpamResourceDiscoveryResult(SdkBaseModel):
    ipam_resource_discovery: Optional[IpamResourceDiscovery] = Field(default=UNSET, alias="IpamResourceDiscovery")


class CreateIpamResourceDiscoveryResultDict(TypedDict):
    ipam_resource_discovery: NotRequired[IpamResourceDiscoveryDict]
