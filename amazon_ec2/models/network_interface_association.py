from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class NetworkInterfaceAssociation(SdkBaseModel):
    allocation_id: Optional[str] = Field(default=UNSET, alias="AllocationId")
    """The allocation ID."""

    association_id: Optional[str] = Field(default=UNSET, alias="AssociationId")
    """The association ID."""

    ip_owner_id: Optional[str] = Field(default=UNSET, alias="IpOwnerId")
    """The ID of the Elastic IP address owner."""

    public_dns_name: Optional[str] = Field(default=UNSET, alias="PublicDnsName")
    """The public DNS name."""

    public_ip: Optional[str] = Field(default=UNSET, alias="PublicIp")
    """The address of the Elastic IP address bound to the network interface."""

    customer_owned_ip: Optional[str] = Field(default=UNSET, alias="CustomerOwnedIp")
    """The customer-owned IP address associated with the network interface."""

    carrier_ip: Optional[str] = Field(default=UNSET, alias="CarrierIp")
    """The carrier IP address associated with the network interface. This option is only available when the network
    interface is in a subnet which is associated with a Wavelength Zone."""


class NetworkInterfaceAssociationDict(TypedDict):
    allocation_id: NotRequired[str]
    association_id: NotRequired[str]
    ip_owner_id: NotRequired[str]
    public_dns_name: NotRequired[str]
    public_ip: NotRequired[str]
    customer_owned_ip: NotRequired[str]
    carrier_ip: NotRequired[str]
