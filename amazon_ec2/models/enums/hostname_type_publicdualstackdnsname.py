from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class HostnameTypePublicdualstackdnsname(str, Enum):
    """The public hostname type. For more information, see EC2 instance hostnames, DNS names, and domains in the Amazon
    EC2 User Guide. public-dual-stack-dns-name: A dual-stack public hostname for a network interface. Requests from
    within the VPC resolve to both the private IPv4 address and the IPv6 Global Unicast Address of the network
    interface. Requests from the internet resolve to both the public IPv4 and the IPv6 GUA address of the network
    interface. public-ipv4-dns-name: An IPv4-enabled public hostname for a network interface. Requests from within the
    VPC resolve to the private primary IPv4 add"""

    PUBLIC_DUAL_STACK_DNS_NAME = "public-dual-stack-dns-name"
    PUBLIC_IPV4_DNS_NAME = "public-ipv4-dns-name"
    PUBLIC_IPV6_DNS_NAME = "public-ipv6-dns-name"

    __str__ = str.__str__


HostnameTypePublicdualstackdnsnameOrStr: TypeAlias = Annotated[
    HostnameTypePublicdualstackdnsname | str, open_enum_validator(HostnameTypePublicdualstackdnsname)
]
