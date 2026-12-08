from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class EndpointIpAddressTypeVariantCrqell(str, Enum):
    """The IP address type for the Client VPN endpoint. Valid values are ipv4 (default) for IPv4 addressing only, ipv6
    for IPv6 addressing only, or dual-stack for both IPv4 and IPv6 addressing. When set to dual-stack, clients can
    connect to the endpoint using either IPv4 or IPv6 addresses.."""

    IPV4 = "ipv4"
    IPV6 = "ipv6"
    DUAL_STACK = "dual-stack"

    __str__ = str.__str__


EndpointIpAddressTypeVariantCrqellOrStr: TypeAlias = Annotated[
    EndpointIpAddressTypeVariantCrqell | str, open_enum_validator(EndpointIpAddressTypeVariantCrqell)
]
