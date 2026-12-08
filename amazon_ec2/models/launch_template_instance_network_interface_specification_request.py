from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .connection_tracking_specification_request import (
    ConnectionTrackingSpecificationRequest,
    ConnectionTrackingSpecificationRequestDict,
)
from .ena_srd_specification_request import EnaSrdSpecificationRequest, EnaSrdSpecificationRequestDict
from .instance_ipv6_address_request import InstanceIpv6AddressRequest, InstanceIpv6AddressRequestDict
from .ipv4_prefix_specification_request import Ipv4PrefixSpecificationRequest, Ipv4PrefixSpecificationRequestDict
from .ipv6_prefix_specification_request import Ipv6PrefixSpecificationRequest, Ipv6PrefixSpecificationRequestDict
from .private_ip_address_specification import PrivateIpAddressSpecification, PrivateIpAddressSpecificationDict


class LaunchTemplateInstanceNetworkInterfaceSpecificationRequest(SdkBaseModel):
    associate_carrier_ip_address: Optional[bool] = Field(default=UNSET, alias="AssociateCarrierIpAddress")
    """Associates a Carrier IP address with eth0 for a new network interface. Use this option when you launch an
    instance in a Wavelength Zone and want to associate a Carrier IP address with the network interface. For more
    information about Carrier IP addresses, see Carrier IP addresses in the Wavelength Developer Guide."""

    associate_public_ip_address: Optional[bool] = Field(default=UNSET, alias="AssociatePublicIpAddress")
    """Associates a public IPv4 address with eth0 for a new network interface. Amazon Web Services charges for all
    public IPv4 addresses, including public IPv4 addresses associated with running instances and Elastic IP addresses.
    For more information, see the Public IPv4 Address tab on the Amazon VPC pricing page."""

    delete_on_termination: Optional[bool] = Field(default=UNSET, alias="DeleteOnTermination")
    """Indicates whether the network interface is deleted when the instance is terminated."""

    description: Optional[str] = Field(default=UNSET, alias="Description")
    """A description for the network interface."""

    device_index: Optional[int] = Field(default=UNSET, alias="DeviceIndex")
    """The device index for the network interface attachment. The primary network interface has a device index of 0.
    Each network interface is of type interface, you must specify a device index. If you create a launch template that
    includes secondary network interfaces but not a primary network interface, then you must add a primary network
    interface as a launch parameter when you launch an instance from the template."""

    groups: Optional[list[str]] = Field(default=UNSET, alias="Groups")
    """The IDs of one or more security groups."""

    interface_type: Optional[str] = Field(default=UNSET, alias="InterfaceType")
    """The type of network interface. To create an Elastic Fabric Adapter (EFA), specify efa or efa. For more
    information, see Elastic Fabric Adapter for AI/ML and HPC workloads on Amazon EC2 in the Amazon EC2 User Guide. If
    you are not creating an EFA, specify interface or omit this parameter. If you specify efa-only, do not assign any IP
    addresses to the network interface. EFA-only network interfaces do not support IP addresses. Valid values: interface
    | efa | efa-only"""

    ipv6_address_count: Optional[int] = Field(default=UNSET, alias="Ipv6AddressCount")
    """The number of IPv6 addresses to assign to a network interface. Amazon EC2 automatically selects the IPv6
    addresses from the subnet range. You can't use this option if specifying specific IPv6 addresses."""

    ipv6_addresses: Optional[list[InstanceIpv6AddressRequest]] = Field(default=UNSET, alias="Ipv6Addresses")
    """One or more specific IPv6 addresses from the IPv6 CIDR block range of your subnet. You can't use this option if
    you're specifying a number of IPv6 addresses."""

    network_interface_id: Optional[str] = Field(default=UNSET, alias="NetworkInterfaceId")
    """The ID of the network interface."""

    private_ip_address: Optional[str] = Field(default=UNSET, alias="PrivateIpAddress")
    """The primary private IPv4 address of the network interface."""

    private_ip_addresses: Optional[list[PrivateIpAddressSpecification]] = Field(
        default=UNSET, alias="PrivateIpAddresses"
    )
    """One or more private IPv4 addresses."""

    secondary_private_ip_address_count: Optional[int] = Field(default=UNSET, alias="SecondaryPrivateIpAddressCount")
    """The number of secondary private IPv4 addresses to assign to a network interface."""

    subnet_id: Optional[str] = Field(default=UNSET, alias="SubnetId")
    """The ID of the subnet for the network interface."""

    network_card_index: Optional[int] = Field(default=UNSET, alias="NetworkCardIndex")
    """The index of the network card. Some instance types support multiple network cards. The primary network interface
    must be assigned to network card index 0. The default is network card index 0."""

    ipv4_prefixes: Optional[list[Ipv4PrefixSpecificationRequest]] = Field(default=UNSET, alias="Ipv4Prefixes")
    """One or more IPv4 prefixes to be assigned to the network interface. You cannot use this option if you use the
    Ipv4PrefixCount option."""

    ipv4_prefix_count: Optional[int] = Field(default=UNSET, alias="Ipv4PrefixCount")
    """The number of IPv4 prefixes to be automatically assigned to the network interface. You cannot use this option if
    you use the Ipv4Prefix option."""

    ipv6_prefixes: Optional[list[Ipv6PrefixSpecificationRequest]] = Field(default=UNSET, alias="Ipv6Prefixes")
    """One or more IPv6 prefixes to be assigned to the network interface. You cannot use this option if you use the
    Ipv6PrefixCount option."""

    ipv6_prefix_count: Optional[int] = Field(default=UNSET, alias="Ipv6PrefixCount")
    """The number of IPv6 prefixes to be automatically assigned to the network interface. You cannot use this option if
    you use the Ipv6Prefix option."""

    primary_ipv6: Optional[bool] = Field(default=UNSET, alias="PrimaryIpv6")
    """The primary IPv6 address of the network interface. When you enable an IPv6 GUA address to be a primary IPv6, the
    first IPv6 GUA will be made the primary IPv6 address until the instance is terminated or the network interface is
    detached. For more information about primary IPv6 addresses, see RunInstances."""

    ena_srd_specification: Optional[EnaSrdSpecificationRequest] = Field(default=UNSET, alias="EnaSrdSpecification")
    connection_tracking_specification: Optional[ConnectionTrackingSpecificationRequest] = Field(
        default=UNSET, alias="ConnectionTrackingSpecification"
    )
    ena_queue_count: Optional[int] = Field(default=UNSET, alias="EnaQueueCount")
    """The number of ENA queues to be created with the instance."""


class LaunchTemplateInstanceNetworkInterfaceSpecificationRequestDict(TypedDict):
    associate_carrier_ip_address: NotRequired[bool]
    associate_public_ip_address: NotRequired[bool]
    delete_on_termination: NotRequired[bool]
    description: NotRequired[str]
    device_index: NotRequired[int]
    groups: NotRequired[list[str]]
    interface_type: NotRequired[str]
    ipv6_address_count: NotRequired[int]
    ipv6_addresses: NotRequired[list[InstanceIpv6AddressRequestDict]]
    network_interface_id: NotRequired[str]
    private_ip_address: NotRequired[str]
    private_ip_addresses: NotRequired[list[PrivateIpAddressSpecificationDict]]
    secondary_private_ip_address_count: NotRequired[int]
    subnet_id: NotRequired[str]
    network_card_index: NotRequired[int]
    ipv4_prefixes: NotRequired[list[Ipv4PrefixSpecificationRequestDict]]
    ipv4_prefix_count: NotRequired[int]
    ipv6_prefixes: NotRequired[list[Ipv6PrefixSpecificationRequestDict]]
    ipv6_prefix_count: NotRequired[int]
    primary_ipv6: NotRequired[bool]
    ena_srd_specification: NotRequired[EnaSrdSpecificationRequestDict]
    connection_tracking_specification: NotRequired[ConnectionTrackingSpecificationRequestDict]
    ena_queue_count: NotRequired[int]
