from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class AddressFamilyIpamPrefixListResolver(str, Enum):
    """The address family (IPv4 or IPv6) for the IPAM prefix list resolver."""

    IPV4 = "ipv4"
    IPV6 = "ipv6"

    __str__ = str.__str__


AddressFamilyIpamPrefixListResolverOrStr: TypeAlias = Annotated[
    AddressFamilyIpamPrefixListResolver | str, open_enum_validator(AddressFamilyIpamPrefixListResolver)
]
