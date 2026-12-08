from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class ServiceType(str, Enum):
    """The type of service."""

    INTERFACE = "Interface"
    GATEWAY = "Gateway"
    GATEWAY_LOAD_BALANCER = "GatewayLoadBalancer"

    __str__ = str.__str__


ServiceTypeOrStr: TypeAlias = Annotated[ServiceType | str, open_enum_validator(ServiceType)]
