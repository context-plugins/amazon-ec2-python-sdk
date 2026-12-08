from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .enums.ip_source import IpSourceOrStr
from .enums.network_interface_attachment_status import NetworkInterfaceAttachmentStatusOrStr
from .enums.resource_type_eip import ResourceTypeEipOrStr
from .ipam_resource_tag import IpamResourceTag, IpamResourceTagDict


class IpamDiscoveredResourceCidr(SdkBaseModel):
    ipam_resource_discovery_id: Optional[str] = Field(default=UNSET, alias="IpamResourceDiscoveryId")
    """The resource discovery ID."""

    resource_region: Optional[str] = Field(default=UNSET, alias="ResourceRegion")
    """The resource Region."""

    resource_id: Optional[str] = Field(default=UNSET, alias="ResourceId")
    """The resource ID."""

    resource_owner_id: Optional[str] = Field(default=UNSET, alias="ResourceOwnerId")
    """The resource owner ID."""

    resource_cidr: Optional[str] = Field(default=UNSET, alias="ResourceCidr")
    """The resource CIDR."""

    ip_source: Optional[IpSourceOrStr] = Field(default=UNSET, alias="IpSource")
    """The source that allocated the IP address space. byoip or amazon indicates public IP address space allocated by
    Amazon or space that you have allocated with Bring your own IP (BYOIP). none indicates private space."""

    resource_type: Optional[ResourceTypeEipOrStr] = Field(default=UNSET, alias="ResourceType")
    """The resource type."""

    resource_tags: Optional[list[IpamResourceTag]] = Field(default=UNSET, alias="ResourceTags")
    """The resource tags."""

    ip_usage: Optional[float] = Field(default=UNSET, alias="IpUsage")
    """The percentage of IP address space in use. To convert the decimal to a percentage, multiply the decimal by 100.
    Note the following: For resources that are VPCs, this is the percentage of IP address space in the VPC that's taken
    up by subnet CIDRs. For resources that are subnets, if the subnet has an IPv4 CIDR provisioned to it, this is the
    percentage of IPv4 address space in the subnet that's in use. If the subnet has an IPv6 CIDR provisioned to it, the
    percentage of IPv6 address space in use is not represented. The percentage of IPv6 address space in use cannot
    currently be calculated. For re"""

    vpc_id: Optional[str] = Field(default=UNSET, alias="VpcId")
    """The VPC ID."""

    subnet_id: Optional[str] = Field(default=UNSET, alias="SubnetId")
    """The subnet ID."""

    network_interface_attachment_status: Optional[NetworkInterfaceAttachmentStatusOrStr] = Field(
        default=UNSET, alias="NetworkInterfaceAttachmentStatus"
    )
    """For elastic network interfaces, this is the status of whether or not the elastic network interface is
    attached."""

    sample_time: Optional[RFC3339DateTime] = Field(default=UNSET, alias="SampleTime")
    """The last successful resource discovery time."""

    availability_zone_id: Optional[str] = Field(default=UNSET, alias="AvailabilityZoneId")
    """The Availability Zone ID."""


class IpamDiscoveredResourceCidrDict(TypedDict):
    ipam_resource_discovery_id: NotRequired[str]
    resource_region: NotRequired[str]
    resource_id: NotRequired[str]
    resource_owner_id: NotRequired[str]
    resource_cidr: NotRequired[str]
    ip_source: NotRequired[IpSourceOrStr]
    resource_type: NotRequired[ResourceTypeEipOrStr]
    resource_tags: NotRequired[list[IpamResourceTagDict]]
    ip_usage: NotRequired[float]
    vpc_id: NotRequired[str]
    subnet_id: NotRequired[str]
    network_interface_attachment_status: NotRequired[NetworkInterfaceAttachmentStatusOrStr]
    sample_time: NotRequired[RFC3339DateTime]
    availability_zone_id: NotRequired[str]
