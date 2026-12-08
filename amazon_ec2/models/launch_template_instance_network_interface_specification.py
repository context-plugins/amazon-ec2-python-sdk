from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .connection_tracking_specification import ConnectionTrackingSpecification, ConnectionTrackingSpecificationDict
from .instance_ipv6_address import InstanceIpv6Address, InstanceIpv6AddressDict
from .ipv4_prefix_specification_response import Ipv4PrefixSpecificationResponse, Ipv4PrefixSpecificationResponseDict
from .ipv6_prefix_specification_response import Ipv6PrefixSpecificationResponse, Ipv6PrefixSpecificationResponseDict
from .launch_template_ena_srd_specification import (
    LaunchTemplateEnaSrdSpecification,
    LaunchTemplateEnaSrdSpecificationDict,
)
from .private_ip_address_specification import PrivateIpAddressSpecification, PrivateIpAddressSpecificationDict


class LaunchTemplateInstanceNetworkInterfaceSpecification(SdkBaseModel):
    associate_carrier_ip_address: Optional[bool] = Field(default=UNSET, alias="AssociateCarrierIpAddress")
    """Indicates whether to associate a Carrier IP address with eth0 for a new network interface. Use this option when
    you launch an instance in a Wavelength Zone and want to associate a Carrier IP address with the network interface.
    For more information about Carrier IP addresses, see Carrier IP address in the Wavelength Developer Guide."""

    associate_public_ip_address: Optional[bool] = Field(default=UNSET, alias="AssociatePublicIpAddress")
    """Indicates whether to associate a public IPv4 address with eth0 for a new network interface. Amazon Web Services
    charges for all public IPv4 addresses, including public IPv4 addresses associated with running instances and Elastic
    IP addresses. For more information, see the Public IPv4 Address tab on the Amazon VPC pricing page."""

    delete_on_termination: Optional[bool] = Field(default=UNSET, alias="DeleteOnTermination")
    """Indicates whether the network interface is deleted when the instance is terminated."""

    description: Optional[str] = Field(default=UNSET, alias="Description")
    """A description for the network interface."""

    device_index: Optional[int] = Field(default=UNSET, alias="DeviceIndex")
    """The device index for the network interface attachment."""

    groups: Optional[list[str]] = Field(default=UNSET, alias="Groups")
    """The IDs of one or more security groups."""

    interface_type: Optional[str] = Field(default=UNSET, alias="InterfaceType")
    """The type of network interface."""

    ipv6_address_count: Optional[int] = Field(default=UNSET, alias="Ipv6AddressCount")
    """The number of IPv6 addresses for the network interface."""

    ipv6_addresses: Optional[list[InstanceIpv6Address]] = Field(default=UNSET, alias="Ipv6Addresses")
    """The IPv6 addresses for the network interface."""

    network_interface_id: Optional[str] = Field(default=UNSET, alias="NetworkInterfaceId")
    """The ID of the network interface."""

    private_ip_address: Optional[str] = Field(default=UNSET, alias="PrivateIpAddress")
    """The primary private IPv4 address of the network interface."""

    private_ip_addresses: Optional[list[PrivateIpAddressSpecification]] = Field(
        default=UNSET, alias="PrivateIpAddresses"
    )
    """One or more private IPv4 addresses."""

    secondary_private_ip_address_count: Optional[int] = Field(default=UNSET, alias="SecondaryPrivateIpAddressCount")
    """The number of secondary private IPv4 addresses for the network interface."""

    subnet_id: Optional[str] = Field(default=UNSET, alias="SubnetId")
    """The ID of the subnet for the network interface."""

    network_card_index: Optional[int] = Field(default=UNSET, alias="NetworkCardIndex")
    """The index of the network card."""

    ipv4_prefixes: Optional[list[Ipv4PrefixSpecificationResponse]] = Field(default=UNSET, alias="Ipv4Prefixes")
    """One or more IPv4 prefixes assigned to the network interface."""

    ipv4_prefix_count: Optional[int] = Field(default=UNSET, alias="Ipv4PrefixCount")
    """The number of IPv4 prefixes that Amazon Web Services automatically assigned to the network interface."""

    ipv6_prefixes: Optional[list[Ipv6PrefixSpecificationResponse]] = Field(default=UNSET, alias="Ipv6Prefixes")
    """One or more IPv6 prefixes assigned to the network interface."""

    ipv6_prefix_count: Optional[int] = Field(default=UNSET, alias="Ipv6PrefixCount")
    """The number of IPv6 prefixes that Amazon Web Services automatically assigned to the network interface."""

    primary_ipv6: Optional[bool] = Field(default=UNSET, alias="PrimaryIpv6")
    """The primary IPv6 address of the network interface. When you enable an IPv6 GUA address to be a primary IPv6, the
    first IPv6 GUA will be made the primary IPv6 address until the instance is terminated or the network interface is
    detached. For more information about primary IPv6 addresses, see RunInstances."""

    ena_srd_specification: Optional[LaunchTemplateEnaSrdSpecification] = Field(
        default=UNSET, alias="EnaSrdSpecification"
    )
    connection_tracking_specification: Optional[ConnectionTrackingSpecification] = Field(
        default=UNSET, alias="ConnectionTrackingSpecification"
    )
    ena_queue_count: Optional[int] = Field(default=UNSET, alias="EnaQueueCount")
    """The number of ENA queues created with the instance."""


class LaunchTemplateInstanceNetworkInterfaceSpecificationDict(TypedDict):
    associate_carrier_ip_address: NotRequired[bool]
    associate_public_ip_address: NotRequired[bool]
    delete_on_termination: NotRequired[bool]
    description: NotRequired[str]
    device_index: NotRequired[int]
    groups: NotRequired[list[str]]
    interface_type: NotRequired[str]
    ipv6_address_count: NotRequired[int]
    ipv6_addresses: NotRequired[list[InstanceIpv6AddressDict]]
    network_interface_id: NotRequired[str]
    private_ip_address: NotRequired[str]
    private_ip_addresses: NotRequired[list[PrivateIpAddressSpecificationDict]]
    secondary_private_ip_address_count: NotRequired[int]
    subnet_id: NotRequired[str]
    network_card_index: NotRequired[int]
    ipv4_prefixes: NotRequired[list[Ipv4PrefixSpecificationResponseDict]]
    ipv4_prefix_count: NotRequired[int]
    ipv6_prefixes: NotRequired[list[Ipv6PrefixSpecificationResponseDict]]
    ipv6_prefix_count: NotRequired[int]
    primary_ipv6: NotRequired[bool]
    ena_srd_specification: NotRequired[LaunchTemplateEnaSrdSpecificationDict]
    connection_tracking_specification: NotRequired[ConnectionTrackingSpecificationDict]
    ena_queue_count: NotRequired[int]
