from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.address_family import AddressFamilyOrStr
from .enums.aws_service import AwsServiceOrStr
from .enums.public_ip_source import PublicIpSourceOrStr
from .ipam_pool_source_resource_request import IpamPoolSourceResourceRequest, IpamPoolSourceResourceRequestDict
from .request_ipam_resource_tag import RequestIpamResourceTag, RequestIpamResourceTagDict
from .tag_specification import TagSpecification, TagSpecificationDict


class ActionCreateIpamPoolRequest(SdkBaseModel):
    action: Literal["CreateIpamPool"] = Field(default="CreateIpamPool", alias="Action")
    version: Literal["2016-11-15"] = Field(default="2016-11-15", alias="Version")
    dry_run: Optional[bool] = Field(default=UNSET, alias="DryRun")
    """A check for whether you have the required permissions for the action without actually making the request and
    provides an error response. If you have the required permissions, the error response is DryRunOperation. Otherwise,
    it is UnauthorizedOperation."""

    ipam_scope_id: str = Field(alias="IpamScopeId")
    """The ID of the scope in which you would like to create the IPAM pool."""

    locale: Optional[str] = Field(default=UNSET, alias="Locale")
    """The locale for the pool should be one of the following: An Amazon Web Services Region where you want this IPAM
    pool to be available for allocations. The network border group for an Amazon Web Services Local Zone where you want
    this IPAM pool to be available for allocations (supported Local Zones). This option is only available for IPAM IPv4
    pools in the public scope. Possible values: Any Amazon Web Services Region or supported Amazon Web Services Local
    Zone. Default is none and means any locale."""

    source_ipam_pool_id: Optional[str] = Field(default=UNSET, alias="SourceIpamPoolId")
    """The ID of the source IPAM pool. Use this option to create a pool within an existing pool. Note that the CIDR you
    provision for the pool within the source pool must be available in the source pool's CIDR range."""

    description: Optional[str] = Field(default=UNSET, alias="Description")
    """A description for the IPAM pool."""

    address_family: AddressFamilyOrStr = Field(alias="AddressFamily")
    """The IP protocol assigned to this IPAM pool. You must choose either IPv4 or IPv6 protocol for a pool."""

    auto_import: Optional[bool] = Field(default=UNSET, alias="AutoImport")
    """If selected, IPAM will continuously look for resources within the CIDR range of this pool and automatically
    import them as allocations into your IPAM. The CIDRs that will be allocated for these resources must not already be
    allocated to other resources in order for the import to succeed. IPAM will import a CIDR regardless of its
    compliance with the pool's allocation rules, so a resource might be imported and subsequently marked as
    noncompliant. If IPAM discovers multiple CIDRs that overlap, IPAM will import the largest CIDR only. If IPAM
    discovers multiple CIDRs with matching CIDRs, IPAM will"""

    publicly_advertisable: Optional[bool] = Field(default=UNSET, alias="PubliclyAdvertisable")
    """Determines if the pool is publicly advertisable. The request can only contain PubliclyAdvertisable if
    AddressFamily is ipv6 and PublicIpSource is byoip."""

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

    allocation_resource_tags: Optional[list[RequestIpamResourceTag]] = Field(
        default=UNSET, alias="AllocationResourceTags"
    )
    """Tags that are required for resources that use CIDRs from this IPAM pool. Resources that do not have these tags
    will not be allowed to allocate space from the pool. If the resources have their tags changed after they have
    allocated space or if the allocation tagging requirements are changed on the pool, the resource may be marked as
    noncompliant."""

    tag_specifications: Optional[list[TagSpecification]] = Field(default=UNSET, alias="TagSpecifications")
    """The key/value combination of a tag assigned to the resource. Use the tag key in the filter name and the tag value
    as the filter value. For example, to find all resources that have a tag with the key Owner and the value TeamA,
    specify tag:Owner for the filter name and TeamA for the filter value."""

    client_token: Optional[str] = Field(default=UNSET, alias="ClientToken")
    """A unique, case-sensitive identifier that you provide to ensure the idempotency of the request. For more
    information, see Ensuring idempotency."""

    aws_service: Optional[AwsServiceOrStr] = Field(default=UNSET, alias="AwsService")
    """Limits which service in Amazon Web Services that the pool can be used in. "ec2", for example, allows users to use
    space for Elastic IP addresses and VPCs."""

    public_ip_source: Optional[PublicIpSourceOrStr] = Field(default=UNSET, alias="PublicIpSource")
    """The IP address source for pools in the public scope. Only used for provisioning IP address CIDRs to pools in the
    public scope. Default is byoip. For more information, see Create IPv6 pools in the Amazon VPC IPAM User Guide. By
    default, you can add only one Amazon-provided IPv6 CIDR block to a top-level IPv6 pool if PublicIpSource is amazon.
    For information on increasing the default limit, see Quotas for your IPAM in the Amazon VPC IPAM User Guide."""

    source_resource: Optional[IpamPoolSourceResourceRequest] = Field(default=UNSET, alias="SourceResource")


class ActionCreateIpamPoolRequestDict(TypedDict):
    action: Literal["CreateIpamPool"]
    version: Literal["2016-11-15"]
    dry_run: NotRequired[bool]
    ipam_scope_id: str
    locale: NotRequired[str]
    source_ipam_pool_id: NotRequired[str]
    description: NotRequired[str]
    address_family: AddressFamilyOrStr
    auto_import: NotRequired[bool]
    publicly_advertisable: NotRequired[bool]
    allocation_min_netmask_length: NotRequired[int]
    allocation_max_netmask_length: NotRequired[int]
    allocation_default_netmask_length: NotRequired[int]
    allocation_resource_tags: NotRequired[list[RequestIpamResourceTagDict]]
    tag_specifications: NotRequired[list[TagSpecificationDict]]
    client_token: NotRequired[str]
    aws_service: NotRequired[AwsServiceOrStr]
    public_ip_source: NotRequired[PublicIpSourceOrStr]
    source_resource: NotRequired[IpamPoolSourceResourceRequestDict]
