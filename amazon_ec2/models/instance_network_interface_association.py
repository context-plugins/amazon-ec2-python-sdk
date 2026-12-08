from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class InstanceNetworkInterfaceAssociation(SdkBaseModel):
    carrier_ip: Optional[str] = Field(default=UNSET, alias="CarrierIp")
    """The carrier IP address associated with the network interface."""

    customer_owned_ip: Optional[str] = Field(default=UNSET, alias="CustomerOwnedIp")
    """The customer-owned IP address associated with the network interface."""

    ip_owner_id: Optional[str] = Field(default=UNSET, alias="IpOwnerId")
    """The ID of the owner of the Elastic IP address."""

    public_dns_name: Optional[str] = Field(default=UNSET, alias="PublicDnsName")
    """The public DNS name."""

    public_ip: Optional[str] = Field(default=UNSET, alias="PublicIp")
    """The public IP address or Elastic IP address bound to the network interface."""


class InstanceNetworkInterfaceAssociationDict(TypedDict):
    carrier_ip: NotRequired[str]
    customer_owned_ip: NotRequired[str]
    ip_owner_id: NotRequired[str]
    public_dns_name: NotRequired[str]
    public_ip: NotRequired[str]
