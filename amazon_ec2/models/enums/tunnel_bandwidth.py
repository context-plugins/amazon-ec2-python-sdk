from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class TunnelBandwidth(str, Enum):
    """The desired bandwidth specification for the VPN connection. standard supports up to 1.25 Gbps per tunnel, while
    large supports up to 5 Gbps per tunnel. Large bandwidth is only available for VPN connections attached to a transit
    gateway or to Cloud WAN. The default value is standard."""

    STANDARD = "standard"
    LARGE = "large"

    __str__ = str.__str__


TunnelBandwidthOrStr: TypeAlias = Annotated[TunnelBandwidth | str, open_enum_validator(TunnelBandwidth)]
