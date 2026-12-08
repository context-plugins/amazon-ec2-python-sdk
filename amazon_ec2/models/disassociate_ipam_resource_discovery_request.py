from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class DisassociateIpamResourceDiscoveryRequest(SdkBaseModel):
    dry_run: Optional[bool] = Field(default=UNSET, alias="DryRun")
    """A check for whether you have the required permissions for the action without actually making the request and
    provides an error response. If you have the required permissions, the error response is DryRunOperation. Otherwise,
    it is UnauthorizedOperation."""

    ipam_resource_discovery_association_id: str = Field(alias="IpamResourceDiscoveryAssociationId")
    """A resource discovery association ID."""


class DisassociateIpamResourceDiscoveryRequestDict(TypedDict):
    dry_run: NotRequired[bool]
    ipam_resource_discovery_association_id: str
