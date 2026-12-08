from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class TrafficIpAddressTypeVariantNcrhjm(str, Enum):
    """The IP address type for traffic within the Client VPN tunnel. Valid values are ipv4 (default) for IPv4 traffic
    only, ipv6 for IPv6 addressing only, or dual-stack for both IPv4 and IPv6 traffic. When set to dual-stack, clients
    can access both IPv4 and IPv6 resources through the VPN ."""

    IPV4 = "ipv4"
    IPV6 = "ipv6"
    DUAL_STACK = "dual-stack"

    __str__ = str.__str__


TrafficIpAddressTypeVariantNcrhjmOrStr: TypeAlias = Annotated[
    TrafficIpAddressTypeVariantNcrhjm | str, open_enum_validator(TrafficIpAddressTypeVariantNcrhjm)
]
