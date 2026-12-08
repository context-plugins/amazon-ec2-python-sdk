from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .add_ipam_operating_region import AddIpamOperatingRegion, AddIpamOperatingRegionDict
from .enums.metered_account import MeteredAccountOrStr
from .enums.tier import TierOrStr
from .remove_ipam_operating_region import RemoveIpamOperatingRegion, RemoveIpamOperatingRegionDict


class ActionModifyIpamRequest(SdkBaseModel):
    action: Literal["ModifyIpam"] = Field(default="ModifyIpam", alias="Action")
    version: Literal["2016-11-15"] = Field(default="2016-11-15", alias="Version")
    dry_run: Optional[bool] = Field(default=UNSET, alias="DryRun")
    """A check for whether you have the required permissions for the action without actually making the request and
    provides an error response. If you have the required permissions, the error response is DryRunOperation. Otherwise,
    it is UnauthorizedOperation."""

    ipam_id: str = Field(alias="IpamId")
    """The ID of the IPAM you want to modify."""

    description: Optional[str] = Field(default=UNSET, alias="Description")
    """The description of the IPAM you want to modify."""

    add_operating_regions: Optional[list[AddIpamOperatingRegion]] = Field(default=UNSET, alias="AddOperatingRegions")
    """Choose the operating Regions for the IPAM. Operating Regions are Amazon Web Services Regions where the IPAM is
    allowed to manage IP address CIDRs. IPAM only discovers and monitors resources in the Amazon Web Services Regions
    you select as operating Regions. For more information about operating Regions, see Create an IPAM in the Amazon VPC
    IPAM User Guide."""

    remove_operating_regions: Optional[list[RemoveIpamOperatingRegion]] = Field(
        default=UNSET, alias="RemoveOperatingRegions"
    )
    """The operating Regions to remove."""

    tier: Optional[TierOrStr] = Field(default=UNSET, alias="Tier")
    """IPAM is offered in a Free Tier and an Advanced Tier. For more information about the features available in each
    tier and the costs associated with the tiers, see Amazon VPC pricing > IPAM tab."""

    enable_private_gua: Optional[bool] = Field(default=UNSET, alias="EnablePrivateGua")
    """Enable this option to use your own GUA ranges as private IPv6 addresses. This option is disabled by default."""

    metered_account: Optional[MeteredAccountOrStr] = Field(default=UNSET, alias="MeteredAccount")
    """A metered account is an Amazon Web Services account that is charged for active IP addresses managed in IPAM. For
    more information, see Enable cost distribution in the Amazon VPC IPAM User Guide. Possible values: ipam-owner
    (default): The Amazon Web Services account which owns the IPAM is charged for all active IP addresses managed in
    IPAM. resource-owner: The Amazon Web Services account that owns the IP address is charged for the active IP
    address."""


class ActionModifyIpamRequestDict(TypedDict):
    action: Literal["ModifyIpam"]
    version: Literal["2016-11-15"]
    dry_run: NotRequired[bool]
    ipam_id: str
    description: NotRequired[str]
    add_operating_regions: NotRequired[list[AddIpamOperatingRegionDict]]
    remove_operating_regions: NotRequired[list[RemoveIpamOperatingRegionDict]]
    tier: NotRequired[TierOrStr]
    enable_private_gua: NotRequired[bool]
    metered_account: NotRequired[MeteredAccountOrStr]
