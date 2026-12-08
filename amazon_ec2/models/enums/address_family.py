from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class AddressFamily(str, Enum):
    """The IP protocol assigned to this IPAM pool. You must choose either IPv4 or IPv6 protocol for a pool."""

    IPV4 = "ipv4"
    IPV6 = "ipv6"

    __str__ = str.__str__


AddressFamilyOrStr: TypeAlias = Annotated[AddressFamily | str, open_enum_validator(AddressFamily)]
