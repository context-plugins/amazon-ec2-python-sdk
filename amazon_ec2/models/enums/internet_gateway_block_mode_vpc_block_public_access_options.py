from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class InternetGatewayBlockModeVpcBlockPublicAccessOptions(str, Enum):
    """The current mode of VPC BPA. off: VPC BPA is not enabled and traffic is allowed to and from internet gateways and
    egress-only internet gateways in this Region. block-bidirectional: Block all traffic to and from internet gateways
    and egress-only internet gateways in this Region (except for excluded VPCs and subnets). block-ingress: Block all
    internet traffic to the VPCs in this Region (except for VPCs or subnets which are excluded). Only traffic to and
    from NAT gateways and egress-only internet gateways is allowed because these gateways only allow outbound
    connections to be established."""

    OFF = "off"
    BLOCK_BIDIRECTIONAL = "block-bidirectional"
    BLOCK_INGRESS = "block-ingress"

    __str__ = str.__str__


InternetGatewayBlockModeVpcBlockPublicAccessOptionsOrStr: TypeAlias = Annotated[
    InternetGatewayBlockModeVpcBlockPublicAccessOptions | str,
    open_enum_validator(InternetGatewayBlockModeVpcBlockPublicAccessOptions),
]
