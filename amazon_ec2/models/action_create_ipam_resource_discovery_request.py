from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .add_ipam_operating_region import AddIpamOperatingRegion, AddIpamOperatingRegionDict
from .tag_specification import TagSpecification, TagSpecificationDict


class ActionCreateIpamResourceDiscoveryRequest(SdkBaseModel):
    action: Literal["CreateIpamResourceDiscovery"] = Field(default="CreateIpamResourceDiscovery", alias="Action")
    version: Literal["2016-11-15"] = Field(default="2016-11-15", alias="Version")
    dry_run: Optional[bool] = Field(default=UNSET, alias="DryRun")
    """A check for whether you have the required permissions for the action without actually making the request and
    provides an error response. If you have the required permissions, the error response is DryRunOperation. Otherwise,
    it is UnauthorizedOperation."""

    description: Optional[str] = Field(default=UNSET, alias="Description")
    """A description for the IPAM resource discovery."""

    operating_regions: Optional[list[AddIpamOperatingRegion]] = Field(default=UNSET, alias="OperatingRegions")
    """Operating Regions for the IPAM resource discovery. Operating Regions are Amazon Web Services Regions where the
    IPAM is allowed to manage IP address CIDRs. IPAM only discovers and monitors resources in the Amazon Web Services
    Regions you select as operating Regions."""

    tag_specifications: Optional[list[TagSpecification]] = Field(default=UNSET, alias="TagSpecifications")
    """Tag specifications for the IPAM resource discovery."""

    client_token: Optional[str] = Field(default=UNSET, alias="ClientToken")
    """A client token for the IPAM resource discovery."""


class ActionCreateIpamResourceDiscoveryRequestDict(TypedDict):
    action: Literal["CreateIpamResourceDiscovery"]
    version: Literal["2016-11-15"]
    dry_run: NotRequired[bool]
    description: NotRequired[str]
    operating_regions: NotRequired[list[AddIpamOperatingRegionDict]]
    tag_specifications: NotRequired[list[TagSpecificationDict]]
    client_token: NotRequired[str]
