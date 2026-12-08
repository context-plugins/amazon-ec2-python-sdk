from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class IpAddressType(str, Enum):
    """The IP address type of the endpoint. If no value is specified, the default value is determined by the IP address
    type of the subnet: dualstack - If the subnet has both IPv4 and IPv6 CIDRs ipv4 - If the subnet has only IPv4 CIDRs
    ipv6 - If the subnet has only IPv6 CIDRs PreserveClientIp is only supported on IPv4 EC2 Instance Connect Endpoints.
    To use PreserveClientIp, the value for IpAddressType must be ipv4."""

    IPV4 = "ipv4"
    DUALSTACK = "dualstack"
    IPV6 = "ipv6"

    __str__ = str.__str__


IpAddressTypeOrStr: TypeAlias = Annotated[IpAddressType | str, open_enum_validator(IpAddressType)]
