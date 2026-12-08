from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class EndpointIpAddressType(str, Enum):
    """The IP address type of the Client VPN endpoint. Possible values are ipv4 for IPv4 addressing only, ipv6 for IPv6
    addressing only, or dual-stack for both IPv4 and IPv6 addressing."""

    IPV4 = "ipv4"
    IPV6 = "ipv6"
    DUAL_STACK = "dual-stack"

    __str__ = str.__str__


EndpointIpAddressTypeOrStr: TypeAlias = Annotated[
    EndpointIpAddressType | str, open_enum_validator(EndpointIpAddressType)
]
