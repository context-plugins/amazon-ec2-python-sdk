from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class ResourceTypeTransitGatewayPolicyTableAssociation(str, Enum):
    """The resource type for the transit gateway policy table association."""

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


ResourceTypeTransitGatewayPolicyTableAssociationOrStr: TypeAlias = Annotated[
    ResourceTypeTransitGatewayPolicyTableAssociation | str,
    open_enum_validator(ResourceTypeTransitGatewayPolicyTableAssociation),
]
