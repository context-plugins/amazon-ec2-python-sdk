from __future__ import annotations

from pydantic import Field
from typing_extensions import NotRequired, TypedDict

from ..core import UNSET, Optional, SdkBaseModel


class PublicIpDnsNameOptions(SdkBaseModel):
    dns_hostname_type: Optional[str] = Field(default=UNSET, alias="DnsHostnameType")
    """The public hostname type. For more information, see EC2 instance hostnames, DNS names, and domains in the Amazon
    EC2 User Guide."""

    public_ipv4_dns_name: Optional[str] = Field(default=UNSET, alias="PublicIpv4DnsName")
    """An IPv4-enabled public hostname for a network interface. Requests from within the VPC resolve to the private
    primary IPv4 address of the network interface. Requests from the internet resolve to the public IPv4 address of the
    network interface."""

    public_ipv6_dns_name: Optional[str] = Field(default=UNSET, alias="PublicIpv6DnsName")
    """An IPv6-enabled public hostname for a network interface. Requests from within the VPC or from the internet
    resolve to the IPv6 GUA of the network interface."""

    public_dual_stack_dns_name: Optional[str] = Field(default=UNSET, alias="PublicDualStackDnsName")
    """A dual-stack public hostname for a network interface. Requests from within the VPC resolve to both the private
    IPv4 address and the IPv6 Global Unicast Address of the network interface. Requests from the internet resolve to
    both the public IPv4 and the IPv6 GUA address of the network interface."""


class PublicIpDnsNameOptionsDict(TypedDict):
    dns_hostname_type: NotRequired[str]
    public_ipv4_dns_name: NotRequired[str]
    public_ipv6_dns_name: NotRequired[str]
    public_dual_stack_dns_name: NotRequired[str]
