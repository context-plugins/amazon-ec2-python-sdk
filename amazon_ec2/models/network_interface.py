from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .connection_tracking_configuration import ConnectionTrackingConfiguration, ConnectionTrackingConfigurationDict
from .enums.interface_type_network_interface import InterfaceTypeNetworkInterfaceOrStr
from .enums.status_network_interface import StatusNetworkInterfaceOrStr
from .group_identifier import GroupIdentifier, GroupIdentifierDict
from .ipv4_prefix_specification import Ipv4PrefixSpecification, Ipv4PrefixSpecificationDict
from .ipv6_prefix_specification import Ipv6PrefixSpecification, Ipv6PrefixSpecificationDict
from .network_interface_association import NetworkInterfaceAssociation, NetworkInterfaceAssociationDict
from .network_interface_attachment import NetworkInterfaceAttachment, NetworkInterfaceAttachmentDict
from .network_interface_ipv6_address import NetworkInterfaceIpv6Address, NetworkInterfaceIpv6AddressDict
from .network_interface_private_ip_address import NetworkInterfacePrivateIpAddress, NetworkInterfacePrivateIpAddressDict
from .operator_response import OperatorResponse, OperatorResponseDict
from .public_ip_dns_name_options import PublicIpDnsNameOptions, PublicIpDnsNameOptionsDict
from .tag_model import TagModel, TagModelDict


class NetworkInterface(SdkBaseModel):
    association: Optional[NetworkInterfaceAssociation] = Field(default=UNSET, alias="Association")
    attachment: Optional[NetworkInterfaceAttachment] = Field(default=UNSET, alias="Attachment")
    availability_zone: Optional[str] = Field(default=UNSET, alias="AvailabilityZone")
    """The Availability Zone."""

    connection_tracking_configuration: Optional[ConnectionTrackingConfiguration] = Field(
        default=UNSET, alias="ConnectionTrackingConfiguration"
    )
    description: Optional[str] = Field(default=UNSET, alias="Description")
    """A description."""

    groups: Optional[list[GroupIdentifier]] = Field(default=UNSET, alias="Groups")
    """Any security groups for the network interface."""

    interface_type: Optional[InterfaceTypeNetworkInterfaceOrStr] = Field(default=UNSET, alias="InterfaceType")
    """The type of network interface."""

    ipv6_addresses: Optional[list[NetworkInterfaceIpv6Address]] = Field(default=UNSET, alias="Ipv6Addresses")
    """The IPv6 addresses associated with the network interface."""

    mac_address: Optional[str] = Field(default=UNSET, alias="MacAddress")
    """The MAC address."""

    network_interface_id: Optional[str] = Field(default=UNSET, alias="NetworkInterfaceId")
    """The ID of the network interface."""

    outpost_arn: Optional[str] = Field(default=UNSET, alias="OutpostArn")
    """The Amazon Resource Name (ARN) of the Outpost."""

    owner_id: Optional[str] = Field(default=UNSET, alias="OwnerId")
    """The Amazon Web Services account ID of the owner of the network interface."""

    private_dns_name: Optional[str] = Field(default=UNSET, alias="PrivateDnsName")
    """The private hostname. For more information, see EC2 instance hostnames, DNS names, and domains in the Amazon EC2
    User Guide."""

    public_dns_name: Optional[str] = Field(default=UNSET, alias="PublicDnsName")
    """A public hostname. For more information, see EC2 instance hostnames, DNS names, and domains in the Amazon EC2
    User Guide."""

    public_ip_dns_name_options: Optional[PublicIpDnsNameOptions] = Field(default=UNSET, alias="PublicIpDnsNameOptions")
    private_ip_address: Optional[str] = Field(default=UNSET, alias="PrivateIpAddress")
    """The IPv4 address of the network interface within the subnet."""

    private_ip_addresses: Optional[list[NetworkInterfacePrivateIpAddress]] = Field(
        default=UNSET, alias="PrivateIpAddresses"
    )
    """The private IPv4 addresses associated with the network interface."""

    ipv4_prefixes: Optional[list[Ipv4PrefixSpecification]] = Field(default=UNSET, alias="Ipv4Prefixes")
    """The IPv4 prefixes that are assigned to the network interface."""

    ipv6_prefixes: Optional[list[Ipv6PrefixSpecification]] = Field(default=UNSET, alias="Ipv6Prefixes")
    """The IPv6 prefixes that are assigned to the network interface."""

    requester_id: Optional[str] = Field(default=UNSET, alias="RequesterId")
    """The alias or Amazon Web Services account ID of the principal or service that created the network interface."""

    requester_managed: Optional[bool] = Field(default=UNSET, alias="RequesterManaged")
    """Indicates whether the network interface is being managed by Amazon Web Services."""

    source_dest_check: Optional[bool] = Field(default=UNSET, alias="SourceDestCheck")
    """Indicates whether source/destination checking is enabled."""

    status: Optional[StatusNetworkInterfaceOrStr] = Field(default=UNSET, alias="Status")
    """The status of the network interface."""

    subnet_id: Optional[str] = Field(default=UNSET, alias="SubnetId")
    """The ID of the subnet."""

    tag_set: Optional[list[TagModel]] = Field(default=UNSET, alias="TagSet")
    """Any tags assigned to the network interface."""

    vpc_id: Optional[str] = Field(default=UNSET, alias="VpcId")
    """The ID of the VPC."""

    deny_all_igw_traffic: Optional[bool] = Field(default=UNSET, alias="DenyAllIgwTraffic")
    """Indicates whether a network interface with an IPv6 address is unreachable from the public internet. If the value
    is true, inbound traffic from the internet is dropped and you cannot assign an elastic IP address to the network
    interface. The network interface is reachable from peered VPCs and resources connected through a transit gateway,
    including on-premises networks."""

    ipv6_native: Optional[bool] = Field(default=UNSET, alias="Ipv6Native")
    """Indicates whether this is an IPv6 only network interface."""

    ipv6_address: Optional[str] = Field(default=UNSET, alias="Ipv6Address")
    """The IPv6 globally unique address associated with the network interface."""

    operator: Optional[OperatorResponse] = Field(default=UNSET, alias="Operator")
    associated_subnets: Optional[list[str]] = Field(default=UNSET, alias="AssociatedSubnets")
    """The subnets associated with this network interface."""

    availability_zone_id: Optional[str] = Field(default=UNSET, alias="AvailabilityZoneId")
    """The ID of the Availability Zone."""


class NetworkInterfaceDict(TypedDict):
    association: NotRequired[NetworkInterfaceAssociationDict]
    attachment: NotRequired[NetworkInterfaceAttachmentDict]
    availability_zone: NotRequired[str]
    connection_tracking_configuration: NotRequired[ConnectionTrackingConfigurationDict]
    description: NotRequired[str]
    groups: NotRequired[list[GroupIdentifierDict]]
    interface_type: NotRequired[InterfaceTypeNetworkInterfaceOrStr]
    ipv6_addresses: NotRequired[list[NetworkInterfaceIpv6AddressDict]]
    mac_address: NotRequired[str]
    network_interface_id: NotRequired[str]
    outpost_arn: NotRequired[str]
    owner_id: NotRequired[str]
    private_dns_name: NotRequired[str]
    public_dns_name: NotRequired[str]
    public_ip_dns_name_options: NotRequired[PublicIpDnsNameOptionsDict]
    private_ip_address: NotRequired[str]
    private_ip_addresses: NotRequired[list[NetworkInterfacePrivateIpAddressDict]]
    ipv4_prefixes: NotRequired[list[Ipv4PrefixSpecificationDict]]
    ipv6_prefixes: NotRequired[list[Ipv6PrefixSpecificationDict]]
    requester_id: NotRequired[str]
    requester_managed: NotRequired[bool]
    source_dest_check: NotRequired[bool]
    status: NotRequired[StatusNetworkInterfaceOrStr]
    subnet_id: NotRequired[str]
    tag_set: NotRequired[list[TagModelDict]]
    vpc_id: NotRequired[str]
    deny_all_igw_traffic: NotRequired[bool]
    ipv6_native: NotRequired[bool]
    ipv6_address: NotRequired[str]
    operator: NotRequired[OperatorResponseDict]
    associated_subnets: NotRequired[list[str]]
    availability_zone_id: NotRequired[str]
