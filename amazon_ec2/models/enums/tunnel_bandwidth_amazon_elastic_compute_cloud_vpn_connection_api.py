from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class TunnelBandwidthAmazonElasticComputeCloudVpnConnectionApi(str, Enum):
    """The desired bandwidth specification for the VPN tunnel, used when creating or modifying VPN connection options to
    set the tunnel's throughput capacity. standard supports up to 1.25 Gbps per tunnel, while large supports up to 5
    Gbps per tunnel. The default value is standard. Existing VPN connections without a bandwidth setting will
    automatically default to standard."""

    STANDARD = "standard"
    LARGE = "large"

    __str__ = str.__str__


TunnelBandwidthAmazonElasticComputeCloudVpnConnectionApiOrStr: TypeAlias = Annotated[
    TunnelBandwidthAmazonElasticComputeCloudVpnConnectionApi | str,
    open_enum_validator(TunnelBandwidthAmazonElasticComputeCloudVpnConnectionApi),
]
