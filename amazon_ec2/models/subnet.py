from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .block_public_access_states import BlockPublicAccessStates, BlockPublicAccessStatesDict
from .enums.state_subnet import StateSubnetOrStr
from .private_dns_name_options_on_launch import PrivateDnsNameOptionsOnLaunch, PrivateDnsNameOptionsOnLaunchDict
from .subnet_ipv6_cidr_block_association import SubnetIpv6CidrBlockAssociation, SubnetIpv6CidrBlockAssociationDict
from .tag_model import TagModel, TagModelDict


class Subnet(SdkBaseModel):
    availability_zone_id: Optional[str] = Field(default=UNSET, alias="AvailabilityZoneId")
    """The AZ ID of the subnet."""

    enable_lni_at_device_index: Optional[int] = Field(default=UNSET, alias="EnableLniAtDeviceIndex")
    """Indicates the device position for local network interfaces in this subnet. For example, 1 indicates local network
    interfaces in this subnet are the secondary network interface (eth1)."""

    map_customer_owned_ip_on_launch: Optional[bool] = Field(default=UNSET, alias="MapCustomerOwnedIpOnLaunch")
    """Indicates whether a network interface created in this subnet (including a network interface created by
    RunInstances) receives a customer-owned IPv4 address."""

    customer_owned_ipv4_pool: Optional[str] = Field(default=UNSET, alias="CustomerOwnedIpv4Pool")
    """The customer-owned IPv4 address pool associated with the subnet."""

    owner_id: Optional[str] = Field(default=UNSET, alias="OwnerId")
    """The ID of the Amazon Web Services account that owns the subnet."""

    assign_ipv6_address_on_creation: Optional[bool] = Field(default=UNSET, alias="AssignIpv6AddressOnCreation")
    """Indicates whether a network interface created in this subnet (including a network interface created by
    RunInstances) receives an IPv6 address."""

    ipv6_cidr_block_association_set: Optional[list[SubnetIpv6CidrBlockAssociation]] = Field(
        default=UNSET, alias="Ipv6CidrBlockAssociationSet"
    )
    """Information about the IPv6 CIDR blocks associated with the subnet."""

    tags: Optional[list[TagModel]] = Field(default=UNSET, alias="Tags")
    """Any tags assigned to the subnet."""

    subnet_arn: Optional[str] = Field(default=UNSET, alias="SubnetArn")
    """The Amazon Resource Name (ARN) of the subnet."""

    outpost_arn: Optional[str] = Field(default=UNSET, alias="OutpostArn")
    """The Amazon Resource Name (ARN) of the Outpost."""

    enable_dns64: Optional[bool] = Field(default=UNSET, alias="EnableDns64")
    """Indicates whether DNS queries made to the Amazon-provided DNS Resolver in this subnet should return synthetic
    IPv6 addresses for IPv4-only destinations."""

    ipv6_native: Optional[bool] = Field(default=UNSET, alias="Ipv6Native")
    """Indicates whether this is an IPv6 only subnet."""

    private_dns_name_options_on_launch: Optional[PrivateDnsNameOptionsOnLaunch] = Field(
        default=UNSET, alias="PrivateDnsNameOptionsOnLaunch"
    )
    block_public_access_states: Optional[BlockPublicAccessStates] = Field(
        default=UNSET, alias="BlockPublicAccessStates"
    )
    type_: Optional[str] = Field(default=UNSET, alias="Type")
    """Indicates if this is a subnet used with Amazon Elastic VMware Service (EVS). Possible values are Elastic VMware
    Service or no value. For more information about Amazon EVS, see Amazon Elastic VMware Service API Reference ."""

    subnet_id: Optional[str] = Field(default=UNSET, alias="SubnetId")
    """The ID of the subnet."""

    state: Optional[StateSubnetOrStr] = Field(default=UNSET, alias="State")
    """The current state of the subnet. failed: The underlying infrastructure to support the subnet failed to provision
    as expected. failed-insufficient-capacity: The underlying infrastructure to support the subnet failed to provision
    due to a shortage of EC2 instance capacity."""

    vpc_id: Optional[str] = Field(default=UNSET, alias="VpcId")
    """The ID of the VPC the subnet is in."""

    cidr_block: Optional[str] = Field(default=UNSET, alias="CidrBlock")
    """The IPv4 CIDR block assigned to the subnet."""

    available_ip_address_count: Optional[int] = Field(default=UNSET, alias="AvailableIpAddressCount")
    """The number of unused private IPv4 addresses in the subnet. The IPv4 addresses for any stopped instances are
    considered unavailable."""

    availability_zone: Optional[str] = Field(default=UNSET, alias="AvailabilityZone")
    """The Availability Zone of the subnet."""

    default_for_az: Optional[bool] = Field(default=UNSET, alias="DefaultForAz")
    """Indicates whether this is the default subnet for the Availability Zone."""

    map_public_ip_on_launch: Optional[bool] = Field(default=UNSET, alias="MapPublicIpOnLaunch")
    """Indicates whether instances launched in this subnet receive a public IPv4 address. Amazon Web Services charges
    for all public IPv4 addresses, including public IPv4 addresses associated with running instances and Elastic IP
    addresses. For more information, see the Public IPv4 Address tab on the Amazon VPC pricing page."""


class SubnetDict(TypedDict):
    availability_zone_id: NotRequired[str]
    enable_lni_at_device_index: NotRequired[int]
    map_customer_owned_ip_on_launch: NotRequired[bool]
    customer_owned_ipv4_pool: NotRequired[str]
    owner_id: NotRequired[str]
    assign_ipv6_address_on_creation: NotRequired[bool]
    ipv6_cidr_block_association_set: NotRequired[list[SubnetIpv6CidrBlockAssociationDict]]
    tags: NotRequired[list[TagModelDict]]
    subnet_arn: NotRequired[str]
    outpost_arn: NotRequired[str]
    enable_dns64: NotRequired[bool]
    ipv6_native: NotRequired[bool]
    private_dns_name_options_on_launch: NotRequired[PrivateDnsNameOptionsOnLaunchDict]
    block_public_access_states: NotRequired[BlockPublicAccessStatesDict]
    type_: NotRequired[str]
    subnet_id: NotRequired[str]
    state: NotRequired[StateSubnetOrStr]
    vpc_id: NotRequired[str]
    cidr_block: NotRequired[str]
    available_ip_address_count: NotRequired[int]
    availability_zone: NotRequired[str]
    default_for_az: NotRequired[bool]
    map_public_ip_on_launch: NotRequired[bool]
