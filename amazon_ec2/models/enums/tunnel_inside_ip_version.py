from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class TunnelInsideIpVersion(str, Enum):
    """Indicates whether the VPN tunnels process IPv4 or IPv6 traffic."""

    IPV4 = "ipv4"
    IPV6 = "ipv6"

    __str__ = str.__str__


TunnelInsideIpVersionOrStr: TypeAlias = Annotated[
    TunnelInsideIpVersion | str, open_enum_validator(TunnelInsideIpVersion)
]
