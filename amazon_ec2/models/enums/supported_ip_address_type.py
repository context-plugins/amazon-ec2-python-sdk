from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class SupportedIpAddressType(str, Enum):
    IPV4 = "ipv4"
    IPV6 = "ipv6"

    __str__ = str.__str__


SupportedIpAddressTypeOrStr: TypeAlias = Annotated[
    SupportedIpAddressType | str, open_enum_validator(SupportedIpAddressType)
]
