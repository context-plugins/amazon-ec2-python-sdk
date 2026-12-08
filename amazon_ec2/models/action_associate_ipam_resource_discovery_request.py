from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .tag_specification import TagSpecification, TagSpecificationDict


class ActionAssociateIpamResourceDiscoveryRequest(SdkBaseModel):
    action: Literal["AssociateIpamResourceDiscovery"] = Field(default="AssociateIpamResourceDiscovery", alias="Action")
    version: Literal["2016-11-15"] = Field(default="2016-11-15", alias="Version")
    dry_run: Optional[bool] = Field(default=UNSET, alias="DryRun")
    """A check for whether you have the required permissions for the action without actually making the request and
    provides an error response. If you have the required permissions, the error response is DryRunOperation. Otherwise,
    it is UnauthorizedOperation."""

    ipam_id: str = Field(alias="IpamId")
    """An IPAM ID."""

    ipam_resource_discovery_id: str = Field(alias="IpamResourceDiscoveryId")
    """A resource discovery ID."""

    tag_specifications: Optional[list[TagSpecification]] = Field(default=UNSET, alias="TagSpecifications")
    """Tag specifications."""

    client_token: Optional[str] = Field(default=UNSET, alias="ClientToken")
    """A client token."""


class ActionAssociateIpamResourceDiscoveryRequestDict(TypedDict):
    action: Literal["AssociateIpamResourceDiscovery"]
    version: Literal["2016-11-15"]
    dry_run: NotRequired[bool]
    ipam_id: str
    ipam_resource_discovery_id: str
    tag_specifications: NotRequired[list[TagSpecificationDict]]
    client_token: NotRequired[str]
