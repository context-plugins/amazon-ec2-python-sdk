from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class AddressFamilyIpamPool(str, Enum):
    """The address family of the pool."""

    IPV4 = "ipv4"
    IPV6 = "ipv6"

    __str__ = str.__str__


AddressFamilyIpamPoolOrStr: TypeAlias = Annotated[
    AddressFamilyIpamPool | str, open_enum_validator(AddressFamilyIpamPool)
]
