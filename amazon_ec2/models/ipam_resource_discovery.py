from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.state_ipam_resource_discovery import StateIpamResourceDiscoveryOrStr
from .ipam_operating_region import IpamOperatingRegion, IpamOperatingRegionDict
from .ipam_organizational_unit_exclusion import IpamOrganizationalUnitExclusion, IpamOrganizationalUnitExclusionDict
from .tag_model import TagModel, TagModelDict


class IpamResourceDiscovery(SdkBaseModel):
    owner_id: Optional[str] = Field(default=UNSET, alias="OwnerId")
    """The ID of the owner."""

    ipam_resource_discovery_id: Optional[str] = Field(default=UNSET, alias="IpamResourceDiscoveryId")
    """The resource discovery ID."""

    ipam_resource_discovery_arn: Optional[str] = Field(default=UNSET, alias="IpamResourceDiscoveryArn")
    """The resource discovery Amazon Resource Name (ARN)."""

    ipam_resource_discovery_region: Optional[str] = Field(default=UNSET, alias="IpamResourceDiscoveryRegion")
    """The resource discovery Region."""

    description: Optional[str] = Field(default=UNSET, alias="Description")
    """The resource discovery description."""

    operating_regions: Optional[list[IpamOperatingRegion]] = Field(default=UNSET, alias="OperatingRegions")
    """The operating Regions for the resource discovery. Operating Regions are Amazon Web Services Regions where the
    IPAM is allowed to manage IP address CIDRs. IPAM only discovers and monitors resources in the Amazon Web Services
    Regions you select as operating Regions."""

    is_default: Optional[bool] = Field(default=UNSET, alias="IsDefault")
    """Defines if the resource discovery is the default. The default resource discovery is the resource discovery
    automatically created when you create an IPAM."""

    state: Optional[StateIpamResourceDiscoveryOrStr] = Field(default=UNSET, alias="State")
    """The lifecycle state of the resource discovery. create-in-progress - Resource discovery is being created.
    create-complete - Resource discovery creation is complete. create-failed - Resource discovery creation has failed.
    modify-in-progress - Resource discovery is being modified. modify-complete - Resource discovery modification is
    complete. modify-failed - Resource discovery modification has failed. delete-in-progress - Resource discovery is
    being deleted. delete-complete - Resource discovery deletion is complete. delete-failed - Resource discovery
    deletion has failed. isolate-in-progress - Ama"""

    tags: Optional[list[TagModel]] = Field(default=UNSET, alias="Tags")
    """A tag is a label that you assign to an Amazon Web Services resource. Each tag consists of a key and an optional
    value. You can use tags to search and filter your resources or track your Amazon Web Services costs."""

    organizational_unit_exclusions: Optional[list[IpamOrganizationalUnitExclusion]] = Field(
        default=UNSET, alias="OrganizationalUnitExclusions"
    )
    """If your IPAM is integrated with Amazon Web Services Organizations and you add an organizational unit (OU)
    exclusion, IPAM will not manage the IP addresses in accounts in that OU exclusion."""


class IpamResourceDiscoveryDict(TypedDict):
    owner_id: NotRequired[str]
    ipam_resource_discovery_id: NotRequired[str]
    ipam_resource_discovery_arn: NotRequired[str]
    ipam_resource_discovery_region: NotRequired[str]
    description: NotRequired[str]
    operating_regions: NotRequired[list[IpamOperatingRegionDict]]
    is_default: NotRequired[bool]
    state: NotRequired[StateIpamResourceDiscoveryOrStr]
    tags: NotRequired[list[TagModelDict]]
    organizational_unit_exclusions: NotRequired[list[IpamOrganizationalUnitExclusionDict]]
