from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .ipam_resource_discovery_association import IpamResourceDiscoveryAssociation, IpamResourceDiscoveryAssociationDict


class DisassociateIpamResourceDiscoveryResult(SdkBaseModel):
    ipam_resource_discovery_association: Optional[IpamResourceDiscoveryAssociation] = Field(
        default=UNSET, alias="IpamResourceDiscoveryAssociation"
    )


class DisassociateIpamResourceDiscoveryResultDict(TypedDict):
    ipam_resource_discovery_association: NotRequired[IpamResourceDiscoveryAssociationDict]
