from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class DestinationTransitGatewayAttachmentTypeTransitGatewayMeteringPolicyRule(str, Enum):
    """The type of the destination transit gateway attachment. Note that the tgw-peering resource type has been
    deprecated. To configure metering policies for Connect, use the transport attachment type."""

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


DestinationTransitGatewayAttachmentTypeTransitGatewayMeteringPolicyRuleOrStr: TypeAlias = Annotated[
    DestinationTransitGatewayAttachmentTypeTransitGatewayMeteringPolicyRule | str,
    open_enum_validator(DestinationTransitGatewayAttachmentTypeTransitGatewayMeteringPolicyRule),
]
