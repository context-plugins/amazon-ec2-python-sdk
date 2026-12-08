from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StateTransitGatewayRoute(str, Enum):
    """The state of the route."""

    PENDING = "pending"
    ACTIVE = "active"
    BLACKHOLE = "blackhole"
    DELETING = "deleting"
    DELETED = "deleted"

    __str__ = str.__str__


StateTransitGatewayRouteOrStr: TypeAlias = Annotated[
    StateTransitGatewayRoute | str, open_enum_validator(StateTransitGatewayRoute)
]
