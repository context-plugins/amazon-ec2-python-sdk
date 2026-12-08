from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .add_ipam_operating_region import AddIpamOperatingRegion, AddIpamOperatingRegionDict
from .enums.metered_account import MeteredAccountOrStr
from .enums.tier import TierOrStr
from .tag_specification import TagSpecification, TagSpecificationDict


class ActionCreateIpamRequest(SdkBaseModel):
    action: Literal["CreateIpam"] = Field(default="CreateIpam", alias="Action")
    version: Literal["2016-11-15"] = Field(default="2016-11-15", alias="Version")
    dry_run: Optional[bool] = Field(default=UNSET, alias="DryRun")
    """A check for whether you have the required permissions for the action without actually making the request and
    provides an error response. If you have the required permissions, the error response is DryRunOperation. Otherwise,
    it is UnauthorizedOperation."""

    description: Optional[str] = Field(default=UNSET, alias="Description")
    """A description for the IPAM."""

    operating_regions: Optional[list[AddIpamOperatingRegion]] = Field(default=UNSET, alias="OperatingRegions")
    """The operating Regions for the IPAM. Operating Regions are Amazon Web Services Regions where the IPAM is allowed
    to manage IP address CIDRs. IPAM only discovers and monitors resources in the Amazon Web Services Regions you select
    as operating Regions. For more information about operating Regions, see Create an IPAM in the Amazon VPC IPAM User
    Guide."""

    tag_specifications: Optional[list[TagSpecification]] = Field(default=UNSET, alias="TagSpecifications")
    """The key/value combination of a tag assigned to the resource. Use the tag key in the filter name and the tag value
    as the filter value. For example, to find all resources that have a tag with the key Owner and the value TeamA,
    specify tag:Owner for the filter name and TeamA for the filter value."""

    client_token: Optional[str] = Field(default=UNSET, alias="ClientToken")
    """A unique, case-sensitive identifier that you provide to ensure the idempotency of the request. For more
    information, see Ensuring idempotency."""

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


class ActionCreateIpamRequestDict(TypedDict):
    action: Literal["CreateIpam"]
    version: Literal["2016-11-15"]
    dry_run: NotRequired[bool]
    description: NotRequired[str]
    operating_regions: NotRequired[list[AddIpamOperatingRegionDict]]
    tag_specifications: NotRequired[list[TagSpecificationDict]]
    client_token: NotRequired[str]
    tier: NotRequired[TierOrStr]
    enable_private_gua: NotRequired[bool]
    metered_account: NotRequired[MeteredAccountOrStr]
