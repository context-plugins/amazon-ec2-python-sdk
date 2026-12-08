from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, RFC3339DateTime, SdkBaseModel
from .enums.address_type import AddressTypeOrStr
from .enums.association_status_amazon_elastic_compute_cloud_operations_api import (
    AssociationStatusAmazonElasticComputeCloudOperationsApiOrStr,
)
from .enums.service import ServiceOrStr
from .ipam_public_address_security_group import IpamPublicAddressSecurityGroup, IpamPublicAddressSecurityGroupDict
from .ipam_public_address_tags import IpamPublicAddressTags, IpamPublicAddressTagsDict


class IpamDiscoveredPublicAddress(SdkBaseModel):
    ipam_resource_discovery_id: Optional[str] = Field(default=UNSET, alias="IpamResourceDiscoveryId")
    """The resource discovery ID."""

    address_region: Optional[str] = Field(default=UNSET, alias="AddressRegion")
    """The Region of the resource the IP address is assigned to."""

    address: Optional[str] = Field(default=UNSET, alias="Address")
    """The IP address."""

    address_owner_id: Optional[str] = Field(default=UNSET, alias="AddressOwnerId")
    """The ID of the owner of the resource the IP address is assigned to."""

    address_allocation_id: Optional[str] = Field(default=UNSET, alias="AddressAllocationId")
    """The allocation ID of the resource the IP address is assigned to."""

    association_status: Optional[AssociationStatusAmazonElasticComputeCloudOperationsApiOrStr] = Field(
        default=UNSET, alias="AssociationStatus"
    )
    """The association status."""

    address_type: Optional[AddressTypeOrStr] = Field(default=UNSET, alias="AddressType")
    """The IP address type."""

    service: Optional[ServiceOrStr] = Field(default=UNSET, alias="Service")
    """The Amazon Web Services service associated with the IP address."""

    service_resource: Optional[str] = Field(default=UNSET, alias="ServiceResource")
    """The resource ARN or ID."""

    vpc_id: Optional[str] = Field(default=UNSET, alias="VpcId")
    """The ID of the VPC that the resource with the assigned IP address is in."""

    subnet_id: Optional[str] = Field(default=UNSET, alias="SubnetId")
    """The ID of the subnet that the resource with the assigned IP address is in."""

    public_ipv4_pool_id: Optional[str] = Field(default=UNSET, alias="PublicIpv4PoolId")
    """The ID of the public IPv4 pool that the resource with the assigned IP address is from."""

    network_interface_id: Optional[str] = Field(default=UNSET, alias="NetworkInterfaceId")
    """The network interface ID of the resource with the assigned IP address."""

    network_interface_description: Optional[str] = Field(default=UNSET, alias="NetworkInterfaceDescription")
    """The description of the network interface that IP address is assigned to."""

    instance_id: Optional[str] = Field(default=UNSET, alias="InstanceId")
    """The instance ID of the instance the assigned IP address is assigned to."""

    tags: Optional[IpamPublicAddressTags] = Field(default=UNSET, alias="Tags")
    network_border_group: Optional[str] = Field(default=UNSET, alias="NetworkBorderGroup")
    """The Availability Zone (AZ) or Local Zone (LZ) network border group that the resource that the IP address is
    assigned to is in. Defaults to an AZ network border group. For more information on available Local Zones, see Local
    Zone availability in the Amazon EC2 User Guide."""

    security_groups: Optional[list[IpamPublicAddressSecurityGroup]] = Field(default=UNSET, alias="SecurityGroups")
    """Security groups associated with the resource that the IP address is assigned to."""

    sample_time: Optional[RFC3339DateTime] = Field(default=UNSET, alias="SampleTime")
    """The last successful resource discovery time."""


class IpamDiscoveredPublicAddressDict(TypedDict):
    ipam_resource_discovery_id: NotRequired[str]
    address_region: NotRequired[str]
    address: NotRequired[str]
    address_owner_id: NotRequired[str]
    address_allocation_id: NotRequired[str]
    association_status: NotRequired[AssociationStatusAmazonElasticComputeCloudOperationsApiOrStr]
    address_type: NotRequired[AddressTypeOrStr]
    service: NotRequired[ServiceOrStr]
    service_resource: NotRequired[str]
    vpc_id: NotRequired[str]
    subnet_id: NotRequired[str]
    public_ipv4_pool_id: NotRequired[str]
    network_interface_id: NotRequired[str]
    network_interface_description: NotRequired[str]
    instance_id: NotRequired[str]
    tags: NotRequired[IpamPublicAddressTagsDict]
    network_border_group: NotRequired[str]
    security_groups: NotRequired[list[IpamPublicAddressSecurityGroupDict]]
    sample_time: NotRequired[RFC3339DateTime]
