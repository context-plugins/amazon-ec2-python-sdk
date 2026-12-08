from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class EndpointType(str, Enum):
    """The type of Verified Access endpoint to create."""

    LOAD_BALANCER = "load-balancer"
    NETWORK_INTERFACE = "network-interface"
    RDS = "rds"
    CIDR = "cidr"

    __str__ = str.__str__


EndpointTypeOrStr: TypeAlias = Annotated[EndpointType | str, open_enum_validator(EndpointType)]
