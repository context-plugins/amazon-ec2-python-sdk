from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .connection_tracking_specification_request import (
    ConnectionTrackingSpecificationRequest,
    ConnectionTrackingSpecificationRequestDict,
)
from .ena_srd_specification_request import EnaSrdSpecificationRequest, EnaSrdSpecificationRequestDict
from .instance_ipv6_address import InstanceIpv6Address, InstanceIpv6AddressDict
from .ipv4_prefix_specification_request import Ipv4PrefixSpecificationRequest, Ipv4PrefixSpecificationRequestDict
from .ipv6_prefix_specification_request import Ipv6PrefixSpecificationRequest, Ipv6PrefixSpecificationRequestDict
from .private_ip_address_specification import PrivateIpAddressSpecification, PrivateIpAddressSpecificationDict


class InstanceNetworkInterfaceSpecification(SdkBaseModel):
    associate_public_ip_address: Optional[bool] = Field(default=UNSET, alias="AssociatePublicIpAddress")
    """Indicates whether to assign a public IPv4 address to an instance you launch in a VPC. The public IP address can
    only be assigned to a network interface for eth0, and can only be assigned to a new network interface, not an
    existing one. You cannot specify more than one network interface in the request. If launching into a default subnet,
    the default value is true. Amazon Web Services charges for all public IPv4 addresses, including public IPv4
    addresses associated with running instances and Elastic IP addresses. For more information, see the Public IPv4
    Address tab on the Amazon VPC pricing pag"""

    delete_on_termination: Optional[bool] = Field(default=UNSET, alias="DeleteOnTermination")
    """If set to true, the interface is deleted when the instance is terminated. You can specify true only if creating a
    new network interface when launching an instance."""

    description: Optional[str] = Field(default=UNSET, alias="Description")
    """The description of the network interface. Applies only if creating a network interface when launching an
    instance."""

    device_index: Optional[int] = Field(default=UNSET, alias="DeviceIndex")
    """The position of the network interface in the attachment order. A primary network interface has a device index of
    0. If you specify a network interface when launching an instance, you must specify the device index."""

    groups: Optional[list[str]] = Field(default=UNSET, alias="Groups")
    """The IDs of the security groups for the network interface. Applies only if creating a network interface when
    launching an instance."""

    ipv6_address_count: Optional[int] = Field(default=UNSET, alias="Ipv6AddressCount")
    """A number of IPv6 addresses to assign to the network interface. Amazon EC2 chooses the IPv6 addresses from the
    range of the subnet. You cannot specify this option and the option to assign specific IPv6 addresses in the same
    request. You can specify this option if you've specified a minimum number of instances to launch."""

    ipv6_addresses: Optional[list[InstanceIpv6Address]] = Field(default=UNSET, alias="Ipv6Addresses")
    """The IPv6 addresses to assign to the network interface. You cannot specify this option and the option to assign a
    number of IPv6 addresses in the same request. You cannot specify this option if you've specified a minimum number of
    instances to launch."""

    network_interface_id: Optional[str] = Field(default=UNSET, alias="NetworkInterfaceId")
    """The ID of the network interface. If you are creating a Spot Fleet, omit this parameter because you can’t specify
    a network interface ID in a launch specification."""

    private_ip_address: Optional[str] = Field(default=UNSET, alias="PrivateIpAddress")
    """The private IPv4 address of the network interface. Applies only if creating a network interface when launching an
    instance. You cannot specify this option if you're launching more than one instance in a RunInstances request."""

    private_ip_addresses: Optional[list[PrivateIpAddressSpecification]] = Field(
        default=UNSET, alias="PrivateIpAddresses"
    )
    """The private IPv4 addresses to assign to the network interface. Only one private IPv4 address can be designated as
    primary. You cannot specify this option if you're launching more than one instance in a RunInstances request."""

    secondary_private_ip_address_count: Optional[int] = Field(default=UNSET, alias="SecondaryPrivateIpAddressCount")
    """The number of secondary private IPv4 addresses. You can’t specify this parameter and also specify a secondary
    private IP address using the PrivateIpAddress parameter."""

    subnet_id: Optional[str] = Field(default=UNSET, alias="SubnetId")
    """The ID of the subnet associated with the network interface. Applies only if creating a network interface when
    launching an instance."""

    associate_carrier_ip_address: Optional[bool] = Field(default=UNSET, alias="AssociateCarrierIpAddress")
    """Indicates whether to assign a carrier IP address to the network interface. You can only assign a carrier IP
    address to a network interface that is in a subnet in a Wavelength Zone. For more information about carrier IP
    addresses, see Carrier IP address in the Amazon Web Services Wavelength Developer Guide."""

    interface_type: Optional[str] = Field(default=UNSET, alias="InterfaceType")
    """The type of network interface. If you specify efa-only, do not assign any IP addresses to the network interface.
    EFA-only network interfaces do not support IP addresses. Valid values: interface | efa | efa-only"""

    network_card_index: Optional[int] = Field(default=UNSET, alias="NetworkCardIndex")
    """The index of the network card. Some instance types support multiple network cards. The primary network interface
    must be assigned to network card index 0. The default is network card index 0. If you are using RequestSpotInstances
    to create Spot Instances, omit this parameter because you can’t specify the network card index when using this API.
    To specify the network card index, use RunInstances."""

    ipv4_prefixes: Optional[list[Ipv4PrefixSpecificationRequest]] = Field(default=UNSET, alias="Ipv4Prefixes")
    """The IPv4 delegated prefixes to be assigned to the network interface. You cannot use this option if you use the
    Ipv4PrefixCount option."""

    ipv4_prefix_count: Optional[int] = Field(default=UNSET, alias="Ipv4PrefixCount")
    """The number of IPv4 delegated prefixes to be automatically assigned to the network interface. You cannot use this
    option if you use the Ipv4Prefix option."""

    ipv6_prefixes: Optional[list[Ipv6PrefixSpecificationRequest]] = Field(default=UNSET, alias="Ipv6Prefixes")
    """The IPv6 delegated prefixes to be assigned to the network interface. You cannot use this option if you use the
    Ipv6PrefixCount option."""

    ipv6_prefix_count: Optional[int] = Field(default=UNSET, alias="Ipv6PrefixCount")
    """The number of IPv6 delegated prefixes to be automatically assigned to the network interface. You cannot use this
    option if you use the Ipv6Prefix option."""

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


class InstanceNetworkInterfaceSpecificationDict(TypedDict):
    associate_public_ip_address: NotRequired[bool]
    delete_on_termination: NotRequired[bool]
    description: NotRequired[str]
    device_index: NotRequired[int]
    groups: NotRequired[list[str]]
    ipv6_address_count: NotRequired[int]
    ipv6_addresses: NotRequired[list[InstanceIpv6AddressDict]]
    network_interface_id: NotRequired[str]
    private_ip_address: NotRequired[str]
    private_ip_addresses: NotRequired[list[PrivateIpAddressSpecificationDict]]
    secondary_private_ip_address_count: NotRequired[int]
    subnet_id: NotRequired[str]
    associate_carrier_ip_address: NotRequired[bool]
    interface_type: NotRequired[str]
    network_card_index: NotRequired[int]
    ipv4_prefixes: NotRequired[list[Ipv4PrefixSpecificationRequestDict]]
    ipv4_prefix_count: NotRequired[int]
    ipv6_prefixes: NotRequired[list[Ipv6PrefixSpecificationRequestDict]]
    ipv6_prefix_count: NotRequired[int]
    primary_ipv6: NotRequired[bool]
    ena_srd_specification: NotRequired[EnaSrdSpecificationRequestDict]
    connection_tracking_specification: NotRequired[ConnectionTrackingSpecificationRequestDict]
    ena_queue_count: NotRequired[int]
