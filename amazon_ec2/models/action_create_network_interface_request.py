from __future__ import annotations

from typing import Literal

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .connection_tracking_specification_request import (
    ConnectionTrackingSpecificationRequest,
    ConnectionTrackingSpecificationRequestDict,
)
from .enums.interface_type_amazon_elastic_compute_cloud_network_interface_api import (
    InterfaceTypeAmazonElasticComputeCloudNetworkInterfaceApiOrStr,
)
from .instance_ipv6_address import InstanceIpv6Address, InstanceIpv6AddressDict
from .ipv4_prefix_specification_request import Ipv4PrefixSpecificationRequest, Ipv4PrefixSpecificationRequestDict
from .ipv6_prefix_specification_request import Ipv6PrefixSpecificationRequest, Ipv6PrefixSpecificationRequestDict
from .operator_request import OperatorRequest, OperatorRequestDict
from .private_ip_address_specification import PrivateIpAddressSpecification, PrivateIpAddressSpecificationDict
from .tag_specification import TagSpecification, TagSpecificationDict


class ActionCreateNetworkInterfaceRequest(SdkBaseModel):
    action: Literal["CreateNetworkInterface"] = Field(default="CreateNetworkInterface", alias="Action")
    version: Literal["2016-11-15"] = Field(default="2016-11-15", alias="Version")
    ipv4_prefixes: Optional[list[Ipv4PrefixSpecificationRequest]] = Field(default=UNSET, alias="Ipv4Prefixes")
    """The IPv4 prefixes assigned to the network interface. You can't specify IPv4 prefixes if you've specified one of
    the following: a count of IPv4 prefixes, specific private IPv4 addresses, or a count of private IPv4 addresses."""

    ipv4_prefix_count: Optional[int] = Field(default=UNSET, alias="Ipv4PrefixCount")
    """The number of IPv4 prefixes that Amazon Web Services automatically assigns to the network interface. You can't
    specify a count of IPv4 prefixes if you've specified one of the following: specific IPv4 prefixes, specific private
    IPv4 addresses, or a count of private IPv4 addresses."""

    ipv6_prefixes: Optional[list[Ipv6PrefixSpecificationRequest]] = Field(default=UNSET, alias="Ipv6Prefixes")
    """The IPv6 prefixes assigned to the network interface. You can't specify IPv6 prefixes if you've specified one of
    the following: a count of IPv6 prefixes, specific IPv6 addresses, or a count of IPv6 addresses."""

    ipv6_prefix_count: Optional[int] = Field(default=UNSET, alias="Ipv6PrefixCount")
    """The number of IPv6 prefixes that Amazon Web Services automatically assigns to the network interface. You can't
    specify a count of IPv6 prefixes if you've specified one of the following: specific IPv6 prefixes, specific IPv6
    addresses, or a count of IPv6 addresses."""

    interface_type: Optional[InterfaceTypeAmazonElasticComputeCloudNetworkInterfaceApiOrStr] = Field(
        default=UNSET, alias="InterfaceType"
    )
    """The type of network interface. The default is interface. If you specify efa-only, do not assign any IP addresses
    to the network interface. EFA-only network interfaces do not support IP addresses. The only supported values are
    interface, efa, efa-only, and trunk."""

    tag_specifications: Optional[list[TagSpecification]] = Field(default=UNSET, alias="TagSpecifications")
    """The tags to apply to the new network interface."""

    client_token: Optional[str] = Field(default=UNSET, alias="ClientToken")
    """Unique, case-sensitive identifier that you provide to ensure the idempotency of the request. For more
    information, see Ensuring idempotency."""

    enable_primary_ipv6: Optional[bool] = Field(default=UNSET, alias="EnablePrimaryIpv6")
    """If you’re creating a network interface in a dual-stack or IPv6-only subnet, you have the option to assign a
    primary IPv6 IP address. A primary IPv6 address is an IPv6 GUA address associated with an ENI that you have enabled
    to use a primary IPv6 address. Use this option if the instance that this ENI will be attached to relies on its IPv6
    address not changing. Amazon Web Services will automatically assign an IPv6 address associated with the ENI attached
    to your instance to be the primary IPv6 address. Once you enable an IPv6 GUA address to be a primary IPv6, you
    cannot disable it. When you enab"""

    connection_tracking_specification: Optional[ConnectionTrackingSpecificationRequest] = Field(
        default=UNSET, alias="ConnectionTrackingSpecification"
    )
    operator: Optional[OperatorRequest] = Field(default=UNSET, alias="Operator")
    subnet_id: str = Field(alias="SubnetId")
    """The ID of the subnet to associate with the network interface."""

    description: Optional[str] = Field(default=UNSET, alias="Description")
    """A description for the network interface."""

    private_ip_address: Optional[str] = Field(default=UNSET, alias="PrivateIpAddress")
    """The primary private IPv4 address of the network interface. If you don't specify an IPv4 address, Amazon EC2
    selects one for you from the subnet's IPv4 CIDR range. If you specify an IP address, you cannot indicate any IP
    addresses specified in privateIpAddresses as primary (only one IP address can be designated as primary)."""

    groups: Optional[list[str]] = Field(default=UNSET, alias="Groups")
    """The IDs of the security groups."""

    private_ip_addresses: Optional[list[PrivateIpAddressSpecification]] = Field(
        default=UNSET, alias="PrivateIpAddresses"
    )
    """The private IPv4 addresses. You can't specify private IPv4 addresses if you've specified one of the following: a
    count of private IPv4 addresses, specific IPv4 prefixes, or a count of IPv4 prefixes."""

    secondary_private_ip_address_count: Optional[int] = Field(default=UNSET, alias="SecondaryPrivateIpAddressCount")
    """The number of secondary private IPv4 addresses to assign to a network interface. When you specify a number of
    secondary IPv4 addresses, Amazon EC2 selects these IP addresses within the subnet's IPv4 CIDR range. You can't
    specify this option and specify more than one private IP address using privateIpAddresses. You can't specify a count
    of private IPv4 addresses if you've specified one of the following: specific private IPv4 addresses, specific IPv4
    prefixes, or a count of IPv4 prefixes."""

    ipv6_addresses: Optional[list[InstanceIpv6Address]] = Field(default=UNSET, alias="Ipv6Addresses")
    """The IPv6 addresses from the IPv6 CIDR block range of your subnet. You can't specify IPv6 addresses using this
    parameter if you've specified one of the following: a count of IPv6 addresses, specific IPv6 prefixes, or a count of
    IPv6 prefixes."""

    ipv6_address_count: Optional[int] = Field(default=UNSET, alias="Ipv6AddressCount")
    """The number of IPv6 addresses to assign to a network interface. Amazon EC2 automatically selects the IPv6
    addresses from the subnet range. You can't specify a count of IPv6 addresses using this parameter if you've
    specified one of the following: specific IPv6 addresses, specific IPv6 prefixes, or a count of IPv6 prefixes. If
    your subnet has the AssignIpv6AddressOnCreation attribute set, you can override that setting by specifying 0 as the
    IPv6 address count."""

    dry_run: Optional[bool] = Field(default=UNSET, alias="DryRun")
    """Checks whether you have the required permissions for the action, without actually making the request, and
    provides an error response. If you have the required permissions, the error response is DryRunOperation. Otherwise,
    it is UnauthorizedOperation."""


class ActionCreateNetworkInterfaceRequestDict(TypedDict):
    action: Literal["CreateNetworkInterface"]
    version: Literal["2016-11-15"]
    ipv4_prefixes: NotRequired[list[Ipv4PrefixSpecificationRequestDict]]
    ipv4_prefix_count: NotRequired[int]
    ipv6_prefixes: NotRequired[list[Ipv6PrefixSpecificationRequestDict]]
    ipv6_prefix_count: NotRequired[int]
    interface_type: NotRequired[InterfaceTypeAmazonElasticComputeCloudNetworkInterfaceApiOrStr]
    tag_specifications: NotRequired[list[TagSpecificationDict]]
    client_token: NotRequired[str]
    enable_primary_ipv6: NotRequired[bool]
    connection_tracking_specification: NotRequired[ConnectionTrackingSpecificationRequestDict]
    operator: NotRequired[OperatorRequestDict]
    subnet_id: str
    description: NotRequired[str]
    private_ip_address: NotRequired[str]
    groups: NotRequired[list[str]]
    private_ip_addresses: NotRequired[list[PrivateIpAddressSpecificationDict]]
    secondary_private_ip_address_count: NotRequired[int]
    ipv6_addresses: NotRequired[list[InstanceIpv6AddressDict]]
    ipv6_address_count: NotRequired[int]
    dry_run: NotRequired[bool]
