from enum import Enum
from typing import Annotated, TypeAlias

from ...core import open_enum_validator


class StateVpnStaticRoute(str, Enum):
    """The current state of the static route."""

    PENDING = "pending"
    AVAILABLE = "available"
    DELETING = "deleting"
    DELETED = "deleted"

    __str__ = str.__str__


StateVpnStaticRouteOrStr: TypeAlias = Annotated[StateVpnStaticRoute | str, open_enum_validator(StateVpnStaticRoute)]
