from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class TunnelBandwidthVpnConnectionOptions(str, Enum):
    """The configured bandwidth for the VPN tunnel. Represents the current throughput capacity setting for the tunnel
    connection. standard tunnel bandwidth supports up to 1.25 Gbps per tunnel while large supports up to 5 Gbps per
    tunnel. If no tunnel bandwidth was specified for the connection, standard is used as the default value."""

    STANDARD = "standard"
    LARGE = "large"

    __str__ = str.__str__


TunnelBandwidthVpnConnectionOptionsOrStr: TypeAlias = Annotated[
    TunnelBandwidthVpnConnectionOptions | str, open_enum_validator(TunnelBandwidthVpnConnectionOptions)
]
