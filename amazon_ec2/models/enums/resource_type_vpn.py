from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class ResourceTypeVpn(str, Enum):
    """The resource type. Note that the tgw-peering resource type has been deprecated."""

    VPC = "vpc"
    VPN = "vpn"
    VPN_CONCENTRATOR = "vpn-concentrator"
    DIRECT_CONNECT_GATEWAY = "direct-connect-gateway"
    CONNECT = "connect"
    PEERING = "peering"
    TGW_PEERING = "tgw-peering"
    NETWORK_FUNCTION = "network-function"
    CLIENT_VPN = "client-vpn"

    __str__ = str.__str__


ResourceTypeVpnOrStr: TypeAlias = Annotated[ResourceTypeVpn | str, open_enum_validator(ResourceTypeVpn)]
