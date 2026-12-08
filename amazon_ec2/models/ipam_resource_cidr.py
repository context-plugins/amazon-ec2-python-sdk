from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.compliance_status import ComplianceStatusOrStr
from .enums.management_state import ManagementStateOrStr
from .enums.overlap_status import OverlapStatusOrStr
from .enums.resource_type_ipam_resource_cidr import ResourceTypeIpamResourceCidrOrStr
from .ipam_resource_tag import IpamResourceTag, IpamResourceTagDict


class IpamResourceCidr(SdkBaseModel):
    ipam_id: Optional[str] = Field(default=UNSET, alias="IpamId")
    """The IPAM ID for an IPAM resource."""

    ipam_scope_id: Optional[str] = Field(default=UNSET, alias="IpamScopeId")
    """The scope ID for an IPAM resource."""

    ipam_pool_id: Optional[str] = Field(default=UNSET, alias="IpamPoolId")
    """The pool ID for an IPAM resource."""

    resource_region: Optional[str] = Field(default=UNSET, alias="ResourceRegion")
    """The Amazon Web Services Region for an IPAM resource."""

    resource_owner_id: Optional[str] = Field(default=UNSET, alias="ResourceOwnerId")
    """The Amazon Web Services account number of the owner of an IPAM resource."""

    resource_id: Optional[str] = Field(default=UNSET, alias="ResourceId")
    """The ID of an IPAM resource."""

    resource_name: Optional[str] = Field(default=UNSET, alias="ResourceName")
    """The name of an IPAM resource."""

    resource_cidr: Optional[str] = Field(default=UNSET, alias="ResourceCidr")
    """The CIDR for an IPAM resource."""

    resource_type: Optional[ResourceTypeIpamResourceCidrOrStr] = Field(default=UNSET, alias="ResourceType")
    """The type of IPAM resource."""

    resource_tags: Optional[list[IpamResourceTag]] = Field(default=UNSET, alias="ResourceTags")
    """The tags for an IPAM resource."""

    ip_usage: Optional[float] = Field(default=UNSET, alias="IpUsage")
    """The percentage of IP address space in use. To convert the decimal to a percentage, multiply the decimal by 100.
    Note the following: For resources that are VPCs, this is the percentage of IP address space in the VPC that's taken
    up by subnet CIDRs. For resources that are subnets, if the subnet has an IPv4 CIDR provisioned to it, this is the
    percentage of IPv4 address space in the subnet that's in use. If the subnet has an IPv6 CIDR provisioned to it, the
    percentage of IPv6 address space in use is not represented. The percentage of IPv6 address space in use cannot
    currently be calculated. For re"""

    compliance_status: Optional[ComplianceStatusOrStr] = Field(default=UNSET, alias="ComplianceStatus")
    """The compliance status of the IPAM resource. For more information on compliance statuses, see Monitor CIDR usage
    by resource in the Amazon VPC IPAM User Guide."""

    management_state: Optional[ManagementStateOrStr] = Field(default=UNSET, alias="ManagementState")
    """The management state of the resource. For more information about management states, see Monitor CIDR usage by
    resource in the Amazon VPC IPAM User Guide."""

    overlap_status: Optional[OverlapStatusOrStr] = Field(default=UNSET, alias="OverlapStatus")
    """The overlap status of an IPAM resource. The overlap status tells you if the CIDR for a resource overlaps with
    another CIDR in the scope. For more information on overlap statuses, see Monitor CIDR usage by resource in the
    Amazon VPC IPAM User Guide."""

    vpc_id: Optional[str] = Field(default=UNSET, alias="VpcId")
    """The ID of a VPC."""

    availability_zone_id: Optional[str] = Field(default=UNSET, alias="AvailabilityZoneId")
    """The Availability Zone ID."""


class IpamResourceCidrDict(TypedDict):
    ipam_id: NotRequired[str]
    ipam_scope_id: NotRequired[str]
    ipam_pool_id: NotRequired[str]
    resource_region: NotRequired[str]
    resource_owner_id: NotRequired[str]
    resource_id: NotRequired[str]
    resource_name: NotRequired[str]
    resource_cidr: NotRequired[str]
    resource_type: NotRequired[ResourceTypeIpamResourceCidrOrStr]
    resource_tags: NotRequired[list[IpamResourceTagDict]]
    ip_usage: NotRequired[float]
    compliance_status: NotRequired[ComplianceStatusOrStr]
    management_state: NotRequired[ManagementStateOrStr]
    overlap_status: NotRequired[OverlapStatusOrStr]
    vpc_id: NotRequired[str]
    availability_zone_id: NotRequired[str]
