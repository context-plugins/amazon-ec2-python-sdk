from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class VpcEndpointType(str, Enum):
    """The type of endpoint. For more information about the types of VPC endpoints, see VPC endpoints in the Amazon Web
    Services PrivateLink User Guide. Default: Gateway"""

    INTERFACE = "Interface"
    GATEWAY = "Gateway"
    GATEWAY_LOAD_BALANCER = "GatewayLoadBalancer"
    RESOURCE = "Resource"
    SERVICE_NETWORK = "ServiceNetwork"
    TUNNEL = "Tunnel"

    __str__ = str.__str__


VpcEndpointTypeOrStr: TypeAlias = Annotated[VpcEndpointType | str, open_enum_validator(VpcEndpointType)]
