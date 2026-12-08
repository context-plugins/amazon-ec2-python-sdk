from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.instance_tenancy_amazon_elastic_compute_cloud_vpc_api import (
    InstanceTenancyAmazonElasticComputeCloudVpcApiOrStr,
)
from .tag_specification import TagSpecification, TagSpecificationDict
from .vpc_encryption_control_configuration import (
    VpcEncryptionControlConfiguration,
    VpcEncryptionControlConfigurationDict,
)


class ActionCreateVpcRequest(SdkBaseModel):
    action: Literal["CreateVpc"] = Field(default="CreateVpc", alias="Action")
    version: Literal["2016-11-15"] = Field(default="2016-11-15", alias="Version")
    cidr_block: Optional[str] = Field(default=UNSET, alias="CidrBlock")
    """The IPv4 network range for the VPC, in CIDR notation. For example, 10.0.0.0/16. We modify the specified CIDR
    block to its canonical form; for example, if you specify 100.68.0.18/18, we modify it to 100.68.0.0/18."""

    ipv6_pool: Optional[str] = Field(default=UNSET, alias="Ipv6Pool")
    """The ID of an IPv6 address pool from which to allocate the IPv6 CIDR block."""

    ipv6_cidr_block: Optional[str] = Field(default=UNSET, alias="Ipv6CidrBlock")
    """The IPv6 CIDR block from the IPv6 address pool. You must also specify Ipv6Pool in the request. To let Amazon
    choose the IPv6 CIDR block for you, omit this parameter."""

    ipv4_ipam_pool_id: Optional[str] = Field(default=UNSET, alias="Ipv4IpamPoolId")
    """The ID of an IPv4 IPAM pool you want to use for allocating this VPC's CIDR. For more information, see What is
    IPAM? in the Amazon VPC IPAM User Guide."""

    ipv4_netmask_length: Optional[int] = Field(default=UNSET, alias="Ipv4NetmaskLength")
    """The netmask length of the IPv4 CIDR you want to allocate to this VPC from an Amazon VPC IP Address Manager (IPAM)
    pool. For more information about IPAM, see What is IPAM? in the Amazon VPC IPAM User Guide."""

    ipv6_ipam_pool_id: Optional[str] = Field(default=UNSET, alias="Ipv6IpamPoolId")
    """The ID of an IPv6 IPAM pool which will be used to allocate this VPC an IPv6 CIDR. IPAM is a VPC feature that you
    can use to automate your IP address management workflows including assigning, tracking, troubleshooting, and
    auditing IP addresses across Amazon Web Services Regions and accounts throughout your Amazon Web Services
    Organization. For more information, see What is IPAM? in the Amazon VPC IPAM User Guide."""

    ipv6_netmask_length: Optional[int] = Field(default=UNSET, alias="Ipv6NetmaskLength")
    """The netmask length of the IPv6 CIDR you want to allocate to this VPC from an Amazon VPC IP Address Manager (IPAM)
    pool. For more information about IPAM, see What is IPAM? in the Amazon VPC IPAM User Guide."""

    ipv6_cidr_block_network_border_group: Optional[str] = Field(default=UNSET, alias="Ipv6CidrBlockNetworkBorderGroup")
    """The name of the location from which we advertise the IPV6 CIDR block. Use this parameter to limit the address to
    this location. You must set AmazonProvidedIpv6CidrBlock to true to use this parameter."""

    vpc_encryption_control: Optional[VpcEncryptionControlConfiguration] = Field(
        default=UNSET, alias="VpcEncryptionControl"
    )
    tag_specifications: Optional[list[TagSpecification]] = Field(default=UNSET, alias="TagSpecifications")
    """The tags to assign to the VPC."""

    dry_run: Optional[bool] = Field(default=UNSET, alias="DryRun")
    """Checks whether you have the required permissions for the action, without actually making the request, and
    provides an error response. If you have the required permissions, the error response is DryRunOperation. Otherwise,
    it is UnauthorizedOperation."""

    instance_tenancy: Optional[InstanceTenancyAmazonElasticComputeCloudVpcApiOrStr] = Field(
        default=UNSET, alias="InstanceTenancy"
    )
    """The tenancy options for instances launched into the VPC. For default, instances are launched with shared tenancy
    by default. You can launch instances with any tenancy into a shared tenancy VPC. For dedicated, instances are
    launched as dedicated tenancy instances by default. You can only launch instances with a tenancy of dedicated or
    host into a dedicated tenancy VPC. Important: The host value cannot be used with this parameter. Use the default or
    dedicated values only. Default: default"""

    amazon_provided_ipv6_cidr_block: Optional[bool] = Field(default=UNSET, alias="AmazonProvidedIpv6CidrBlock")
    """Requests an Amazon-provided IPv6 CIDR block with a /56 prefix length for the VPC. You cannot specify the range of
    IP addresses, or the size of the CIDR block."""


class ActionCreateVpcRequestDict(TypedDict):
    action: Literal["CreateVpc"]
    version: Literal["2016-11-15"]
    cidr_block: NotRequired[str]
    ipv6_pool: NotRequired[str]
    ipv6_cidr_block: NotRequired[str]
    ipv4_ipam_pool_id: NotRequired[str]
    ipv4_netmask_length: NotRequired[int]
    ipv6_ipam_pool_id: NotRequired[str]
    ipv6_netmask_length: NotRequired[int]
    ipv6_cidr_block_network_border_group: NotRequired[str]
    vpc_encryption_control: NotRequired[VpcEncryptionControlConfigurationDict]
    tag_specifications: NotRequired[list[TagSpecificationDict]]
    dry_run: NotRequired[bool]
    instance_tenancy: NotRequired[InstanceTenancyAmazonElasticComputeCloudVpcApiOrStr]
    amazon_provided_ipv6_cidr_block: NotRequired[bool]
