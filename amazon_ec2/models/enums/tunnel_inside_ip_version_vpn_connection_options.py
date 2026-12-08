from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class TunnelInsideIpVersionVpnConnectionOptions(str, Enum):
    """Indicates whether the VPN tunnels process IPv4 or IPv6 traffic."""

    IPV4 = "ipv4"
    IPV6 = "ipv6"

    __str__ = str.__str__


TunnelInsideIpVersionVpnConnectionOptionsOrStr: TypeAlias = Annotated[
    TunnelInsideIpVersionVpnConnectionOptions | str, open_enum_validator(TunnelInsideIpVersionVpnConnectionOptions)
]
