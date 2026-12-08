from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class ResourceTypeTransitGatewayMulticastGroup(str, Enum):
    """The type of resource, for example a VPC attachment."""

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


ResourceTypeTransitGatewayMulticastGroupOrStr: TypeAlias = Annotated[
    ResourceTypeTransitGatewayMulticastGroup | str, open_enum_validator(ResourceTypeTransitGatewayMulticastGroup)
]
