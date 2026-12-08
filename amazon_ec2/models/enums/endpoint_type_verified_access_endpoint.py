from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class EndpointTypeVerifiedAccessEndpoint(str, Enum):
    """The type of Amazon Web Services Verified Access endpoint. Incoming application requests will be sent to an IP
    address, load balancer or a network interface depending on the endpoint type specified."""

    LOAD_BALANCER = "load-balancer"
    NETWORK_INTERFACE = "network-interface"
    RDS = "rds"
    CIDR = "cidr"

    __str__ = str.__str__


EndpointTypeVerifiedAccessEndpointOrStr: TypeAlias = Annotated[
    EndpointTypeVerifiedAccessEndpoint | str, open_enum_validator(EndpointTypeVerifiedAccessEndpoint)
]
