from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .scheduled_instances_ipv6_address import ScheduledInstancesIpv6Address, ScheduledInstancesIpv6AddressDict
from .scheduled_instances_private_ip_address_config import (
    ScheduledInstancesPrivateIpAddressConfig,
    ScheduledInstancesPrivateIpAddressConfigDict,
)


class ScheduledInstancesNetworkInterface(SdkBaseModel):
    associate_public_ip_address: Optional[bool] = Field(default=UNSET, alias="AssociatePublicIpAddress")
    """Indicates whether to assign a public IPv4 address to instances launched in a VPC. The public IPv4 address can
    only be assigned to a network interface for eth0, and can only be assigned to a new network interface, not an
    existing one. You cannot specify more than one network interface in the request. If launching into a default subnet,
    the default value is true. Amazon Web Services charges for all public IPv4 addresses, including public IPv4
    addresses associated with running instances and Elastic IP addresses. For more information, see the Public IPv4
    Address tab on the Amazon VPC pricing page."""

    delete_on_termination: Optional[bool] = Field(default=UNSET, alias="DeleteOnTermination")
    """Indicates whether to delete the interface when the instance is terminated."""

    description: Optional[str] = Field(default=UNSET, alias="Description")
    """The description."""

    device_index: Optional[int] = Field(default=UNSET, alias="DeviceIndex")
    """The index of the device for the network interface attachment."""

    groups: Optional[list[str]] = Field(default=UNSET, alias="Groups")
    """The IDs of the security groups."""

    ipv6_address_count: Optional[int] = Field(default=UNSET, alias="Ipv6AddressCount")
    """The number of IPv6 addresses to assign to the network interface. The IPv6 addresses are automatically selected
    from the subnet range."""

    ipv6_addresses: Optional[list[ScheduledInstancesIpv6Address]] = Field(default=UNSET, alias="Ipv6Addresses")
    """The specific IPv6 addresses from the subnet range."""

    network_interface_id: Optional[str] = Field(default=UNSET, alias="NetworkInterfaceId")
    """The ID of the network interface."""

    private_ip_address: Optional[str] = Field(default=UNSET, alias="PrivateIpAddress")
    """The IPv4 address of the network interface within the subnet."""

    private_ip_address_configs: Optional[list[ScheduledInstancesPrivateIpAddressConfig]] = Field(
        default=UNSET, alias="PrivateIpAddressConfigs"
    )
    """The private IPv4 addresses."""

    secondary_private_ip_address_count: Optional[int] = Field(default=UNSET, alias="SecondaryPrivateIpAddressCount")
    """The number of secondary private IPv4 addresses."""

    subnet_id: Optional[str] = Field(default=UNSET, alias="SubnetId")
    """The ID of the subnet."""


class ScheduledInstancesNetworkInterfaceDict(TypedDict):
    associate_public_ip_address: NotRequired[bool]
    delete_on_termination: NotRequired[bool]
    description: NotRequired[str]
    device_index: NotRequired[int]
    groups: NotRequired[list[str]]
    ipv6_address_count: NotRequired[int]
    ipv6_addresses: NotRequired[list[ScheduledInstancesIpv6AddressDict]]
    network_interface_id: NotRequired[str]
    private_ip_address: NotRequired[str]
    private_ip_address_configs: NotRequired[list[ScheduledInstancesPrivateIpAddressConfigDict]]
    secondary_private_ip_address_count: NotRequired[int]
    subnet_id: NotRequired[str]
