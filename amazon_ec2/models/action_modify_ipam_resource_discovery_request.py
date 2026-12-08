from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .add_ipam_operating_region import AddIpamOperatingRegion, AddIpamOperatingRegionDict
from .add_ipam_organizational_unit_exclusion import (
    AddIpamOrganizationalUnitExclusion,
    AddIpamOrganizationalUnitExclusionDict,
)
from .remove_ipam_operating_region import RemoveIpamOperatingRegion, RemoveIpamOperatingRegionDict
from .remove_ipam_organizational_unit_exclusion import (
    RemoveIpamOrganizationalUnitExclusion,
    RemoveIpamOrganizationalUnitExclusionDict,
)


class ActionModifyIpamResourceDiscoveryRequest(SdkBaseModel):
    action: Literal["ModifyIpamResourceDiscovery"] = Field(default="ModifyIpamResourceDiscovery", alias="Action")
    version: Literal["2016-11-15"] = Field(default="2016-11-15", alias="Version")
    dry_run: Optional[bool] = Field(default=UNSET, alias="DryRun")
    """A check for whether you have the required permissions for the action without actually making the request and
    provides an error response. If you have the required permissions, the error response is DryRunOperation. Otherwise,
    it is UnauthorizedOperation."""

    ipam_resource_discovery_id: str = Field(alias="IpamResourceDiscoveryId")
    """A resource discovery ID."""

    description: Optional[str] = Field(default=UNSET, alias="Description")
    """A resource discovery description."""

    add_operating_regions: Optional[list[AddIpamOperatingRegion]] = Field(default=UNSET, alias="AddOperatingRegions")
    """Add operating Regions to the resource discovery. Operating Regions are Amazon Web Services Regions where the IPAM
    is allowed to manage IP address CIDRs. IPAM only discovers and monitors resources in the Amazon Web Services Regions
    you select as operating Regions."""

    remove_operating_regions: Optional[list[RemoveIpamOperatingRegion]] = Field(
        default=UNSET, alias="RemoveOperatingRegions"
    )
    """Remove operating Regions."""

    add_organizational_unit_exclusions: Optional[list[AddIpamOrganizationalUnitExclusion]] = Field(
        default=UNSET, alias="AddOrganizationalUnitExclusions"
    )
    """Add an Organizational Unit (OU) exclusion to your IPAM. If your IPAM is integrated with Amazon Web Services
    Organizations and you add an organizational unit (OU) exclusion, IPAM will not manage the IP addresses in accounts
    in that OU exclusion. There is a limit on the number of exclusions you can create. For more information, see Quotas
    for your IPAM in the Amazon VPC IPAM User Guide. The resulting set of exclusions must not result in "overlap",
    meaning two or more OU exclusions must not exclude the same OU. For more information and examples, see the Amazon
    Web Services CLI request process in"""

    remove_organizational_unit_exclusions: Optional[list[RemoveIpamOrganizationalUnitExclusion]] = Field(
        default=UNSET, alias="RemoveOrganizationalUnitExclusions"
    )
    """Remove an Organizational Unit (OU) exclusion to your IPAM. If your IPAM is integrated with Amazon Web Services
    Organizations and you add an organizational unit (OU) exclusion, IPAM will not manage the IP addresses in accounts
    in that OU exclusion. There is a limit on the number of exclusions you can create. For more information, see Quotas
    for your IPAM in the Amazon VPC IPAM User Guide. The resulting set of exclusions must not result in "overlap",
    meaning two or more OU exclusions must not exclude the same OU. For more information and examples, see the Amazon
    Web Services CLI request process"""


class ActionModifyIpamResourceDiscoveryRequestDict(TypedDict):
    action: Literal["ModifyIpamResourceDiscovery"]
    version: Literal["2016-11-15"]
    dry_run: NotRequired[bool]
    ipam_resource_discovery_id: str
    description: NotRequired[str]
    add_operating_regions: NotRequired[list[AddIpamOperatingRegionDict]]
    remove_operating_regions: NotRequired[list[RemoveIpamOperatingRegionDict]]
    add_organizational_unit_exclusions: NotRequired[list[AddIpamOrganizationalUnitExclusionDict]]
    remove_organizational_unit_exclusions: NotRequired[list[RemoveIpamOrganizationalUnitExclusionDict]]
