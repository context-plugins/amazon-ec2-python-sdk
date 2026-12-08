from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel
from .enums.domain import DomainOrStr
from .enums.service_managed import ServiceManagedOrStr
from .tag_model import TagModel, TagModelDict


class Address(SdkBaseModel):
    allocation_id: Optional[str] = Field(default=UNSET, alias="AllocationId")
    """The ID representing the allocation of the address."""

    association_id: Optional[str] = Field(default=UNSET, alias="AssociationId")
    """The ID representing the association of the address with an instance."""

    domain: Optional[DomainOrStr] = Field(default=UNSET, alias="Domain")
    """The network (vpc)."""

    network_interface_id: Optional[str] = Field(default=UNSET, alias="NetworkInterfaceId")
    """The ID of the network interface."""

    network_interface_owner_id: Optional[str] = Field(default=UNSET, alias="NetworkInterfaceOwnerId")
    """The ID of the Amazon Web Services account that owns the network interface."""

    private_ip_address: Optional[str] = Field(default=UNSET, alias="PrivateIpAddress")
    """The private IP address associated with the Elastic IP address."""

    tags: Optional[list[TagModel]] = Field(default=UNSET, alias="Tags")
    """Any tags assigned to the Elastic IP address."""

    public_ipv4_pool: Optional[str] = Field(default=UNSET, alias="PublicIpv4Pool")
    """The ID of an address pool."""

    network_border_group: Optional[str] = Field(default=UNSET, alias="NetworkBorderGroup")
    """The name of the unique set of Availability Zones, Local Zones, or Wavelength Zones from which Amazon Web Services
    advertises IP addresses."""

    customer_owned_ip: Optional[str] = Field(default=UNSET, alias="CustomerOwnedIp")
    """The customer-owned IP address."""

    customer_owned_ipv4_pool: Optional[str] = Field(default=UNSET, alias="CustomerOwnedIpv4Pool")
    """The ID of the customer-owned address pool."""

    carrier_ip: Optional[str] = Field(default=UNSET, alias="CarrierIp")
    """The carrier IP address associated. This option is only available for network interfaces which reside in a subnet
    in a Wavelength Zone (for example an EC2 instance)."""

    subnet_id: Optional[str] = Field(default=UNSET, alias="SubnetId")
    """The ID of the subnet where the IP address is allocated."""

    service_managed: Optional[ServiceManagedOrStr] = Field(default=UNSET, alias="ServiceManaged")
    """The service that manages the elastic IP address. The only option supported today is alb."""

    instance_id: Optional[str] = Field(default=UNSET, alias="InstanceId")
    """The ID of the instance that the address is associated with (if any)."""

    public_ip: Optional[str] = Field(default=UNSET, alias="PublicIp")
    """The Elastic IP address."""


class AddressDict(TypedDict):
    allocation_id: NotRequired[str]
    association_id: NotRequired[str]
    domain: NotRequired[DomainOrStr]
    network_interface_id: NotRequired[str]
    network_interface_owner_id: NotRequired[str]
    private_ip_address: NotRequired[str]
    tags: NotRequired[list[TagModelDict]]
    public_ipv4_pool: NotRequired[str]
    network_border_group: NotRequired[str]
    customer_owned_ip: NotRequired[str]
    customer_owned_ipv4_pool: NotRequired[str]
    carrier_ip: NotRequired[str]
    subnet_id: NotRequired[str]
    service_managed: NotRequired[ServiceManagedOrStr]
    instance_id: NotRequired[str]
    public_ip: NotRequired[str]
