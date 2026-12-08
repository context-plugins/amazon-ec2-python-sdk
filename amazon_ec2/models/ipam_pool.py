from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.address_family_ipam_pool import AddressFamilyIpamPoolOrStr
from .enums.aws_service import AwsServiceOrStr
from .enums.ipam_scope_type import IpamScopeTypeOrStr
from .enums.public_ip_source_ipam_pool import PublicIpSourceIpamPoolOrStr
from .enums.state_amazon_elastic_compute_cloud_ipam_pool_api import StateAmazonElasticComputeCloudIpamPoolApiOrStr
from .ipam_pool_source_resource import IpamPoolSourceResource, IpamPoolSourceResourceDict
from .ipam_resource_tag import IpamResourceTag, IpamResourceTagDict
from .tag_model import TagModel, TagModelDict


class IpamPool(SdkBaseModel):
    owner_id: Optional[str] = Field(default=UNSET, alias="OwnerId")
    """The Amazon Web Services account ID of the owner of the IPAM pool."""

    ipam_pool_id: Optional[str] = Field(default=UNSET, alias="IpamPoolId")
    """The ID of the IPAM pool."""

    source_ipam_pool_id: Optional[str] = Field(default=UNSET, alias="SourceIpamPoolId")
    """The ID of the source IPAM pool. You can use this option to create an IPAM pool within an existing source pool."""

    ipam_pool_arn: Optional[str] = Field(default=UNSET, alias="IpamPoolArn")
    """The Amazon Resource Name (ARN) of the IPAM pool."""

    ipam_scope_arn: Optional[str] = Field(default=UNSET, alias="IpamScopeArn")
    """The ARN of the scope of the IPAM pool."""

    ipam_scope_type: Optional[IpamScopeTypeOrStr] = Field(default=UNSET, alias="IpamScopeType")
    """In IPAM, a scope is the highest-level container within IPAM. An IPAM contains two default scopes. Each scope
    represents the IP space for a single network. The private scope is intended for all private IP address space. The
    public scope is intended for all public IP address space. Scopes enable you to reuse IP addresses across multiple
    unconnected networks without causing IP address overlap or conflict."""

    ipam_arn: Optional[str] = Field(default=UNSET, alias="IpamArn")
    """The ARN of the IPAM."""

    ipam_region: Optional[str] = Field(default=UNSET, alias="IpamRegion")
    """The Amazon Web Services Region of the IPAM pool."""

    locale: Optional[str] = Field(default=UNSET, alias="Locale")
    """The locale of the IPAM pool. The locale for the pool should be one of the following: An Amazon Web Services
    Region where you want this IPAM pool to be available for allocations. The network border group for an Amazon Web
    Services Local Zone where you want this IPAM pool to be available for allocations (supported Local Zones). This
    option is only available for IPAM IPv4 pools in the public scope. If you choose an Amazon Web Services Region for
    locale that has not been configured as an operating Region for the IPAM, you'll get an error."""

    pool_depth: Optional[int] = Field(default=UNSET, alias="PoolDepth")
    """The depth of pools in your IPAM pool. The pool depth quota is 10. For more information, see Quotas in IPAM in the
    Amazon VPC IPAM User Guide."""

    state: Optional[StateAmazonElasticComputeCloudIpamPoolApiOrStr] = Field(default=UNSET, alias="State")
    """The state of the IPAM pool."""

    state_message: Optional[str] = Field(default=UNSET, alias="StateMessage")
    """The state message."""

    description: Optional[str] = Field(default=UNSET, alias="Description")
    """The description of the IPAM pool."""

    auto_import: Optional[bool] = Field(default=UNSET, alias="AutoImport")
    """If selected, IPAM will continuously look for resources within the CIDR range of this pool and automatically
    import them as allocations into your IPAM. The CIDRs that will be allocated for these resources must not already be
    allocated to other resources in order for the import to succeed. IPAM will import a CIDR regardless of its
    compliance with the pool's allocation rules, so a resource might be imported and subsequently marked as
    noncompliant. If IPAM discovers multiple CIDRs that overlap, IPAM will import the largest CIDR only. If IPAM
    discovers multiple CIDRs with matching CIDRs, IPAM will"""

    publicly_advertisable: Optional[bool] = Field(default=UNSET, alias="PubliclyAdvertisable")
    """Determines if a pool is publicly advertisable. This option is not available for pools with AddressFamily set to
    ipv4."""

    address_family: Optional[AddressFamilyIpamPoolOrStr] = Field(default=UNSET, alias="AddressFamily")
    """The address family of the pool."""

    allocation_min_netmask_length: Optional[int] = Field(default=UNSET, alias="AllocationMinNetmaskLength")
    """The minimum netmask length required for CIDR allocations in this IPAM pool to be compliant. The minimum netmask
    length must be less than the maximum netmask length. Possible netmask lengths for IPv4 addresses are 0 - 32.
    Possible netmask lengths for IPv6 addresses are 0 - 128."""

    allocation_max_netmask_length: Optional[int] = Field(default=UNSET, alias="AllocationMaxNetmaskLength")
    """The maximum netmask length possible for CIDR allocations in this IPAM pool to be compliant. The maximum netmask
    length must be greater than the minimum netmask length. Possible netmask lengths for IPv4 addresses are 0 - 32.
    Possible netmask lengths for IPv6 addresses are 0 - 128."""

    allocation_default_netmask_length: Optional[int] = Field(default=UNSET, alias="AllocationDefaultNetmaskLength")
    """The default netmask length for allocations added to this pool. If, for example, the CIDR assigned to this pool is
    10.0.0.0/8 and you enter 16 here, new allocations will default to 10.0.0.0/16."""

    allocation_resource_tags: Optional[list[IpamResourceTag]] = Field(default=UNSET, alias="AllocationResourceTags")
    """Tags that are required for resources that use CIDRs from this IPAM pool. Resources that do not have these tags
    will not be allowed to allocate space from the pool. If the resources have their tags changed after they have
    allocated space or if the allocation tagging requirements are changed on the pool, the resource may be marked as
    noncompliant."""

    tags: Optional[list[TagModel]] = Field(default=UNSET, alias="Tags")
    """The key/value combination of a tag assigned to the resource. Use the tag key in the filter name and the tag value
    as the filter value. For example, to find all resources that have a tag with the key Owner and the value TeamA,
    specify tag:Owner for the filter name and TeamA for the filter value."""

    aws_service: Optional[AwsServiceOrStr] = Field(default=UNSET, alias="AwsService")
    """Limits which service in Amazon Web Services that the pool can be used in. "ec2", for example, allows users to use
    space for Elastic IP addresses and VPCs."""

    public_ip_source: Optional[PublicIpSourceIpamPoolOrStr] = Field(default=UNSET, alias="PublicIpSource")
    """The IP address source for pools in the public scope. Only used for provisioning IP address CIDRs to pools in the
    public scope. Default is BYOIP. For more information, see Create IPv6 pools in the Amazon VPC IPAM User Guide. By
    default, you can add only one Amazon-provided IPv6 CIDR block to a top-level IPv6 pool. For information on
    increasing the default limit, see Quotas for your IPAM in the Amazon VPC IPAM User Guide."""

    source_resource: Optional[IpamPoolSourceResource] = Field(default=UNSET, alias="SourceResource")


class IpamPoolDict(TypedDict):
    owner_id: NotRequired[str]
    ipam_pool_id: NotRequired[str]
    source_ipam_pool_id: NotRequired[str]
    ipam_pool_arn: NotRequired[str]
    ipam_scope_arn: NotRequired[str]
    ipam_scope_type: NotRequired[IpamScopeTypeOrStr]
    ipam_arn: NotRequired[str]
    ipam_region: NotRequired[str]
    locale: NotRequired[str]
    pool_depth: NotRequired[int]
    state: NotRequired[StateAmazonElasticComputeCloudIpamPoolApiOrStr]
    state_message: NotRequired[str]
    description: NotRequired[str]
    auto_import: NotRequired[bool]
    publicly_advertisable: NotRequired[bool]
    address_family: NotRequired[AddressFamilyIpamPoolOrStr]
    allocation_min_netmask_length: NotRequired[int]
    allocation_max_netmask_length: NotRequired[int]
    allocation_default_netmask_length: NotRequired[int]
    allocation_resource_tags: NotRequired[list[IpamResourceTagDict]]
    tags: NotRequired[list[TagModelDict]]
    aws_service: NotRequired[AwsServiceOrStr]
    public_ip_source: NotRequired[PublicIpSourceIpamPoolOrStr]
    source_resource: NotRequired[IpamPoolSourceResourceDict]
