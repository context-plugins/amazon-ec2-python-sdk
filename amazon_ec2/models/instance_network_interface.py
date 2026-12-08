from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .connection_tracking_specification_response import (
    ConnectionTrackingSpecificationResponse,
    ConnectionTrackingSpecificationResponseDict,
)
from .enums.status_instance_network_interface import StatusInstanceNetworkInterfaceOrStr
from .group_identifier import GroupIdentifier, GroupIdentifierDict
from .instance_ipv4_prefix import InstanceIpv4Prefix, InstanceIpv4PrefixDict
from .instance_ipv6_address import InstanceIpv6Address, InstanceIpv6AddressDict
from .instance_ipv6_prefix import InstanceIpv6Prefix, InstanceIpv6PrefixDict
from .instance_network_interface_association import (
    InstanceNetworkInterfaceAssociation,
    InstanceNetworkInterfaceAssociationDict,
)
from .instance_network_interface_attachment import (
    InstanceNetworkInterfaceAttachment,
    InstanceNetworkInterfaceAttachmentDict,
)
from .instance_private_ip_address import InstancePrivateIpAddress, InstancePrivateIpAddressDict
from .operator_response import OperatorResponse, OperatorResponseDict


class InstanceNetworkInterface(SdkBaseModel):
    association: Optional[InstanceNetworkInterfaceAssociation] = Field(default=UNSET, alias="Association")
    attachment: Optional[InstanceNetworkInterfaceAttachment] = Field(default=UNSET, alias="Attachment")
    description: Optional[str] = Field(default=UNSET, alias="Description")
    """The description."""

    groups: Optional[list[GroupIdentifier]] = Field(default=UNSET, alias="Groups")
    """The security groups."""

    ipv6_addresses: Optional[list[InstanceIpv6Address]] = Field(default=UNSET, alias="Ipv6Addresses")
    """The IPv6 addresses associated with the network interface."""

    mac_address: Optional[str] = Field(default=UNSET, alias="MacAddress")
    """The MAC address."""

    network_interface_id: Optional[str] = Field(default=UNSET, alias="NetworkInterfaceId")
    """The ID of the network interface."""

    owner_id: Optional[str] = Field(default=UNSET, alias="OwnerId")
    """The ID of the Amazon Web Services account that created the network interface."""

    private_dns_name: Optional[str] = Field(default=UNSET, alias="PrivateDnsName")
    """The private DNS name."""

    private_ip_address: Optional[str] = Field(default=UNSET, alias="PrivateIpAddress")
    """The IPv4 address of the network interface within the subnet."""

    private_ip_addresses: Optional[list[InstancePrivateIpAddress]] = Field(default=UNSET, alias="PrivateIpAddresses")
    """The private IPv4 addresses associated with the network interface."""

    source_dest_check: Optional[bool] = Field(default=UNSET, alias="SourceDestCheck")
    """Indicates whether source/destination checking is enabled."""

    status: Optional[StatusInstanceNetworkInterfaceOrStr] = Field(default=UNSET, alias="Status")
    """The status of the network interface."""

    subnet_id: Optional[str] = Field(default=UNSET, alias="SubnetId")
    """The ID of the subnet."""

    vpc_id: Optional[str] = Field(default=UNSET, alias="VpcId")
    """The ID of the VPC."""

    interface_type: Optional[str] = Field(default=UNSET, alias="InterfaceType")
    """The type of network interface. Valid values: interface | efa | efa-only | evs | trunk"""

    ipv4_prefixes: Optional[list[InstanceIpv4Prefix]] = Field(default=UNSET, alias="Ipv4Prefixes")
    """The IPv4 delegated prefixes that are assigned to the network interface."""

    ipv6_prefixes: Optional[list[InstanceIpv6Prefix]] = Field(default=UNSET, alias="Ipv6Prefixes")
    """The IPv6 delegated prefixes that are assigned to the network interface."""

    connection_tracking_configuration: Optional[ConnectionTrackingSpecificationResponse] = Field(
        default=UNSET, alias="ConnectionTrackingConfiguration"
    )
    operator: Optional[OperatorResponse] = Field(default=UNSET, alias="Operator")


class InstanceNetworkInterfaceDict(TypedDict):
    association: NotRequired[InstanceNetworkInterfaceAssociationDict]
    attachment: NotRequired[InstanceNetworkInterfaceAttachmentDict]
    description: NotRequired[str]
    groups: NotRequired[list[GroupIdentifierDict]]
    ipv6_addresses: NotRequired[list[InstanceIpv6AddressDict]]
    mac_address: NotRequired[str]
    network_interface_id: NotRequired[str]
    owner_id: NotRequired[str]
    private_dns_name: NotRequired[str]
    private_ip_address: NotRequired[str]
    private_ip_addresses: NotRequired[list[InstancePrivateIpAddressDict]]
    source_dest_check: NotRequired[bool]
    status: NotRequired[StatusInstanceNetworkInterfaceOrStr]
    subnet_id: NotRequired[str]
    vpc_id: NotRequired[str]
    interface_type: NotRequired[str]
    ipv4_prefixes: NotRequired[list[InstanceIpv4PrefixDict]]
    ipv6_prefixes: NotRequired[list[InstanceIpv6PrefixDict]]
    connection_tracking_configuration: NotRequired[ConnectionTrackingSpecificationResponseDict]
    operator: NotRequired[OperatorResponseDict]
