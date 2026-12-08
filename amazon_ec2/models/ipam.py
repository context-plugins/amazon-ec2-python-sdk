from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.metered_account import MeteredAccountOrStr
from .enums.state_amazon_elastic_compute_cloud_ipam_api import StateAmazonElasticComputeCloudIpamApiOrStr
from .enums.tier import TierOrStr
from .ipam_operating_region import IpamOperatingRegion, IpamOperatingRegionDict
from .tag_model import TagModel, TagModelDict


class Ipam(SdkBaseModel):
    owner_id: Optional[str] = Field(default=UNSET, alias="OwnerId")
    """The Amazon Web Services account ID of the owner of the IPAM."""

    ipam_id: Optional[str] = Field(default=UNSET, alias="IpamId")
    """The ID of the IPAM."""

    ipam_arn: Optional[str] = Field(default=UNSET, alias="IpamArn")
    """The Amazon Resource Name (ARN) of the IPAM."""

    ipam_region: Optional[str] = Field(default=UNSET, alias="IpamRegion")
    """The Amazon Web Services Region of the IPAM."""

    public_default_scope_id: Optional[str] = Field(default=UNSET, alias="PublicDefaultScopeId")
    """The ID of the IPAM's default public scope."""

    private_default_scope_id: Optional[str] = Field(default=UNSET, alias="PrivateDefaultScopeId")
    """The ID of the IPAM's default private scope."""

    scope_count: Optional[int] = Field(default=UNSET, alias="ScopeCount")
    """The number of scopes in the IPAM. The scope quota is 5. For more information on quotas, see Quotas in IPAM in the
    Amazon VPC IPAM User Guide."""

    description: Optional[str] = Field(default=UNSET, alias="Description")
    """The description for the IPAM."""

    operating_regions: Optional[list[IpamOperatingRegion]] = Field(default=UNSET, alias="OperatingRegions")
    """The operating Regions for an IPAM. Operating Regions are Amazon Web Services Regions where the IPAM is allowed to
    manage IP address CIDRs. IPAM only discovers and monitors resources in the Amazon Web Services Regions you select as
    operating Regions. For more information about operating Regions, see Create an IPAM in the Amazon VPC IPAM User
    Guide."""

    state: Optional[StateAmazonElasticComputeCloudIpamApiOrStr] = Field(default=UNSET, alias="State")
    """The state of the IPAM."""

    tags: Optional[list[TagModel]] = Field(default=UNSET, alias="Tags")
    """The key/value combination of a tag assigned to the resource. Use the tag key in the filter name and the tag value
    as the filter value. For example, to find all resources that have a tag with the key Owner and the value TeamA,
    specify tag:Owner for the filter name and TeamA for the filter value."""

    default_resource_discovery_id: Optional[str] = Field(default=UNSET, alias="DefaultResourceDiscoveryId")
    """The IPAM's default resource discovery ID."""

    default_resource_discovery_association_id: Optional[str] = Field(
        default=UNSET, alias="DefaultResourceDiscoveryAssociationId"
    )
    """The IPAM's default resource discovery association ID."""

    resource_discovery_association_count: Optional[int] = Field(
        default=UNSET, alias="ResourceDiscoveryAssociationCount"
    )
    """The IPAM's resource discovery association count."""

    state_message: Optional[str] = Field(default=UNSET, alias="StateMessage")
    """The state message."""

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


class IpamDict(TypedDict):
    owner_id: NotRequired[str]
    ipam_id: NotRequired[str]
    ipam_arn: NotRequired[str]
    ipam_region: NotRequired[str]
    public_default_scope_id: NotRequired[str]
    private_default_scope_id: NotRequired[str]
    scope_count: NotRequired[int]
    description: NotRequired[str]
    operating_regions: NotRequired[list[IpamOperatingRegionDict]]
    state: NotRequired[StateAmazonElasticComputeCloudIpamApiOrStr]
    tags: NotRequired[list[TagModelDict]]
    default_resource_discovery_id: NotRequired[str]
    default_resource_discovery_association_id: NotRequired[str]
    resource_discovery_association_count: NotRequired[int]
    state_message: NotRequired[str]
    tier: NotRequired[TierOrStr]
    enable_private_gua: NotRequired[bool]
    metered_account: NotRequired[MeteredAccountOrStr]
