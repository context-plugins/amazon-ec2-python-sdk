from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class VpcEndpointTypeVpcEndpoint(str, Enum):
    """The type of endpoint. For more information about the types of VPC endpoints, see VPC endpoints in the Amazon Web
    Services PrivateLink User Guide."""

    INTERFACE = "Interface"
    GATEWAY = "Gateway"
    GATEWAY_LOAD_BALANCER = "GatewayLoadBalancer"
    RESOURCE = "Resource"
    SERVICE_NETWORK = "ServiceNetwork"
    TUNNEL = "Tunnel"

    __str__ = str.__str__


VpcEndpointTypeVpcEndpointOrStr: TypeAlias = Annotated[
    VpcEndpointTypeVpcEndpoint | str, open_enum_validator(VpcEndpointTypeVpcEndpoint)
]
