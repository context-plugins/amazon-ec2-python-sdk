from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class NetworkInterfaceIpv6Address(SdkBaseModel):
    ipv6_address: Optional[str] = Field(default=UNSET, alias="Ipv6Address")
    """The IPv6 address."""

    public_ipv6_dns_name: Optional[str] = Field(default=UNSET, alias="PublicIpv6DnsName")
    """An IPv6-enabled public hostname for a network interface. Requests from within the VPC or from the internet
    resolve to the IPv6 GUA of the network interface. For more information, see EC2 instance hostnames, DNS names, and
    domains in the Amazon EC2 User Guide."""

    is_primary_ipv6: Optional[bool] = Field(default=UNSET, alias="IsPrimaryIpv6")
    """Determines if an IPv6 address associated with a network interface is the primary IPv6 address. When you enable an
    IPv6 GUA address to be a primary IPv6, the first IPv6 GUA will be made the primary IPv6 address until the instance
    is terminated or the network interface is detached. For more information, see ModifyNetworkInterfaceAttribute."""


class NetworkInterfaceIpv6AddressDict(TypedDict):
    ipv6_address: NotRequired[str]
    public_ipv6_dns_name: NotRequired[str]
    is_primary_ipv6: NotRequired[bool]
