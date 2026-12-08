from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StateTransitGatewayMulticastDomain(str, Enum):
    """The state of the transit gateway multicast domain."""

    PENDING = "pending"
    AVAILABLE = "available"
    DELETING = "deleting"
    DELETED = "deleted"

    __str__ = str.__str__


StateTransitGatewayMulticastDomainOrStr: TypeAlias = Annotated[
    StateTransitGatewayMulticastDomain | str, open_enum_validator(StateTransitGatewayMulticastDomain)
]
