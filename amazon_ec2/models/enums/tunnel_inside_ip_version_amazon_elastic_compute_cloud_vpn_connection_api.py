from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class TunnelInsideIpVersionAmazonElasticComputeCloudVpnConnectionApi(str, Enum):
    """Indicate whether the VPN tunnels process IPv4 or IPv6 traffic. Default: ipv4"""

    IPV4 = "ipv4"
    IPV6 = "ipv6"

    __str__ = str.__str__


TunnelInsideIpVersionAmazonElasticComputeCloudVpnConnectionApiOrStr: TypeAlias = Annotated[
    TunnelInsideIpVersionAmazonElasticComputeCloudVpnConnectionApi | str,
    open_enum_validator(TunnelInsideIpVersionAmazonElasticComputeCloudVpnConnectionApi),
]
