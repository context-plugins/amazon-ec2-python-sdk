from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class InterfaceTypeNetworkInterface(str, Enum):
    """The type of network interface."""

    INTERFACE = "interface"
    NAT_GATEWAY = "natGateway"
    EFA = "efa"
    EFA_ONLY = "efa-only"
    TRUNK = "trunk"
    LOAD_BALANCER = "load_balancer"
    NETWORK_LOAD_BALANCER = "network_load_balancer"
    VPC_ENDPOINT = "vpc_endpoint"
    BRANCH = "branch"
    TRANSIT_GATEWAY = "transit_gateway"
    LAMBDA = "lambda"
    QUICKSIGHT = "quicksight"
    GLOBAL_ACCELERATOR_MANAGED = "global_accelerator_managed"
    API_GATEWAY_MANAGED = "api_gateway_managed"
    GATEWAY_LOAD_BALANCER = "gateway_load_balancer"
    GATEWAY_LOAD_BALANCER_ENDPOINT = "gateway_load_balancer_endpoint"
    IOT_RULES_MANAGED = "iot_rules_managed"
    AWS_CODESTAR_CONNECTIONS_MANAGED = "aws_codestar_connections_managed"

    __str__ = str.__str__


InterfaceTypeNetworkInterfaceOrStr: TypeAlias = Annotated[
    InterfaceTypeNetworkInterface | str, open_enum_validator(InterfaceTypeNetworkInterface)
]
