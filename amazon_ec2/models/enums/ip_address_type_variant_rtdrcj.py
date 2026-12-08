from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class IpAddressTypeVariantRtdrcj(str, Enum):
    """The new IP address type for the EC2 Instance Connect Endpoint. PreserveClientIp is only supported on IPv4 EC2
    Instance Connect Endpoints. To use PreserveClientIp, the value for IpAddressType must be ipv4."""

    IPV4 = "ipv4"
    DUALSTACK = "dualstack"
    IPV6 = "ipv6"

    __str__ = str.__str__


IpAddressTypeVariantRtdrcjOrStr: TypeAlias = Annotated[
    IpAddressTypeVariantRtdrcj | str, open_enum_validator(IpAddressTypeVariantRtdrcj)
]
