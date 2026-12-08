from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StateTransitGatewayRouteTable(str, Enum):
    """The state of the transit gateway route table."""

    PENDING = "pending"
    AVAILABLE = "available"
    DELETING = "deleting"
    DELETED = "deleted"

    __str__ = str.__str__


StateTransitGatewayRouteTableOrStr: TypeAlias = Annotated[
    StateTransitGatewayRouteTable | str, open_enum_validator(StateTransitGatewayRouteTable)
]
